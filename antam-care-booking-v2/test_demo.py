from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
html=(p/'AnTamCare-Booking-Management-Demo.html').read_text(encoding='utf-8'); results=[]; errors=[]
def go(page,route):
    page.evaluate('(r)=>location.hash="#/"+r',route);page.wait_for_timeout(120)
def ok(s):
    results.append(s+' PASS');print(results[-1],flush=True)
def shot(page,name):
    page.evaluate("document.querySelector('#toast').classList.remove('show')")
    page.screenshot(path=str(p/'previews'/name),full_page=True,animations='disabled')
def fit(page,route): assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(route,page.evaluate('document.documentElement.scrollWidth'))
with sync_playwright() as w:
    executable=shutil.which('chromium') or shutil.which('chrome') or shutil.which('msedge')
    launch_args={'headless':True,'args':['--no-sandbox']}
    if executable:
        launch_args['executable_path']=executable
    b=w.chromium.launch(**launch_args)
    page=b.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce',accept_downloads=True);page.set_default_timeout(4000);page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html)
    assert page.locator('.service-card').count()==4 and page.locator('.admin-entry').is_visible();ok('Public homepage and Admin link')
    go(page,'booking?service=cham-soc-tai-nha');page.locator('#name').fill('Khách demo 99');page.locator('#phone').fill('0900000099');page.locator('#area').fill('Cần Thơ');page.locator('#booking-form input[name=consent]').check();page.locator('#booking-form button[type=submit]').click();page.wait_for_url('**#/booking/kiem-tra');page.locator('#submit-request').click();page.wait_for_url('**#/booking/hoan-tat');assert 'ATC-DEMO-0113' in page.locator('#copy-code').inner_text();page.locator('a[href="#/admin/booking/ATC-DEMO-0113"]').click();page.wait_for_url('**#/admin/booking/ATC-DEMO-0113');page.locator('.ad-new').wait_for();ok('Public booking received by Admin with identical ID')
    page.locator('[data-ad-action=consult]').click();assert page.locator('.ad-new').is_visible();page.locator('#ad-owner select').select_option('NV01');page.locator('#ad-owner button').click();page.locator('[data-ad-action=consult]').click();assert page.locator('.ad-consult').is_visible();ok('Assignment required; start consultation')
    page.locator('#ad-note-form textarea').fill('Đã trao đổi nhu cầu chăm sóc mẫu.');page.locator('#ad-note-form button').click();assert page.get_by_text('Đã trao đổi nhu cầu chăm sóc mẫu.',exact=True).is_visible();page.locator('[data-ad-action=await]').click();page.locator('.ad-modal textarea').fill('Khách demo đang xác nhận lịch.');page.locator('.ad-modal button[type=submit]').click();assert page.locator('.ad-await').is_visible();ok('Consultation note and awaiting confirmation')
    page.locator('[data-ad-action=confirm]').click();page.locator('.ad-modal textarea').fill('Khách demo đã đồng ý lịch.');page.locator('.ad-modal button[type=submit]').click();assert page.locator('.ad-modal').is_visible();page.locator('.ad-modal [name=capacity]').check();page.locator('.ad-modal [name=agreed]').check();page.locator('.ad-modal button[type=submit]').click();assert page.locator('.ad-confirmed').is_visible();shot(page,'03-booking-detail.png');ok('Confirmation requires capacity and customer agreement')
    go(page,'admin/lich');assert page.locator('.ad-event').filter(has_text='Khách demo 99').count()==1;shot(page,'04-calendar.png');ok('Confirmed booking visible in calendar')
    go(page,'admin/booking/ATC-DEMO-0113');page.locator('[data-ad-action=confirm]').click();page.locator('.ad-modal [name=time]').fill('10:30');page.locator('.ad-modal textarea').fill('Đổi giờ theo yêu cầu mẫu.');page.locator('.ad-modal [name=capacity]').check();page.locator('.ad-modal [name=agreed]').check();page.locator('.ad-modal button[type=submit]').click();assert page.get_by_text('10:30',exact=True).is_visible();ok('Reschedule confirmed booking')
    page.locator('[data-ad-action=cancel]').click();page.locator('.ad-modal textarea').fill('Khách thay đổi nhu cầu mẫu.');page.locator('.ad-modal button[type=submit]').click();assert page.locator('.ad-cancelled').is_visible();go(page,'admin/lich');assert page.locator('.ad-event').filter(has_text='Khách demo 99').count()==0;ok('Cancel removes active event')
    go(page,'admin/booking/tao-moi?service=cham-soc-tai-nha');assert page.locator('#ad-create [name=service]').input_value()=='cham-soc-tai-nha';shot(page,'05-create-booking.png')
    for k,v in {'name':'Khách hotline demo','phone':'0900000098','area':'Cần Thơ'}.items():page.locator(f'#ad-create [name={k}]').fill(v)
    page.locator('#ad-create [name=consent]').check();page.locator('#ad-create button[type=submit]').click();page.wait_for_url('**#/admin/booking/ATC-DEMO-0114');page.locator('.ad-new').wait_for();go(page,'admin/booking/ATC-DEMO-0114/sua');page.locator('#ad-create [name=area]').fill('Hà Nội');page.locator('#ad-create button[type=submit]').click();page.wait_for_url('**#/admin/booking/ATC-DEMO-0114');page.get_by_text('Hà Nội',exact=True).wait_for();ok('Manual booking creation and edit')
    go(page,'admin/booking');page.locator('#ad-filter [name=q]').fill('Khách hotline demo');page.locator('#ad-filter button[type=submit]').click();assert page.locator('.ad-table tbody tr').count()==1
    with page.expect_download() as dl:page.locator('[data-ad-action=export]').click()
    assert dl.value.suggested_filename.endswith('.csv');page.locator('[data-ad-action=clear-filter]').click();assert page.locator('.ad-table tbody tr').count()==8;page.locator('[data-ad-action=next-page]').click();assert page.locator('.ad-table tbody tr').count()==6;page.locator('[data-ad-action=prev-page]').click();shot(page,'02-booking-list.png');ok('Search, pagination and CSV')
    go(page,'admin');shot(page,'01-dashboard.png');go(page,'admin/bao-cao');page.locator('#ad-report-source').select_option('Website');assert page.locator('.ad-kpi strong').first.inner_text()!='14';shot(page,'06-report.png');ok('Report filter')
    go(page,'admin/booking/ATC-DEMO-0104');page.locator('[data-ad-action=close]').click();page.locator('.ad-modal textarea').fill('Hoàn tất theo dõi yêu cầu mẫu.');page.locator('.ad-modal input[type=checkbox]').check();page.locator('.ad-modal button[type=submit]').click();assert page.locator('.ad-closed').is_visible();ok('Close confirmed booking')
    routes=['admin','admin/booking','admin/booking/ATC-DEMO-0101','admin/booking/tao-moi','admin/booking/ATC-DEMO-0101/sua','admin/lich','admin/khach-hang','admin/dich-vu','admin/tu-van-vien','admin/bao-cao','admin/cau-hinh','admin/unknown']
    for route in routes:go(page,route);fit(page,route);assert page.locator('.ad-head h1').count()==1
    ok('12 Admin routes desktop')
    mobile=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce');mobile.set_default_timeout(4000);mobile.on('pageerror',lambda e:errors.append(str(e)));mobile.set_content(html)
    for route in routes:go(mobile,route);fit(mobile,route)
    go(mobile,'admin');shot(mobile,'07-dashboard-mobile.png');mobile.locator('.ad-mobile').click();assert mobile.locator('.ad-side').is_visible();mobile.locator('.ad-nav a[href="#/admin/booking"]').click();mobile.wait_for_url('**#/admin/booking');ok('12 Admin routes mobile and mobile navigation')
    for width in [320,768,1024,1920]:
        page.set_viewport_size({'width':width,'height':900})
        for route in ['admin','admin/booking','admin/booking/tao-moi','admin/booking/ATC-DEMO-0101','admin/lich']:go(page,route);fit(page,(route,width))
    ok('Five Admin routes at 320/768/1024/1920px')
    go(page,'admin/cau-hinh');page.locator('[data-ad-action=reset]').click();page.locator('.ad-modal input[type=checkbox]').check();page.locator('.ad-modal button[type=submit]').click();go(page,'admin');assert page.locator('.ad-kpi strong').first.inner_text()=='12';ok('Reset demo with confirmation')
    public=['','dich-vu','dich-vu/cham-soc-tai-nha','dich-vu/cham-soc-tai-benh-vien','dich-vu/cham-soc-nguoi-cao-tuoi','dich-vu/dieu-duong-tai-nha','booking','ve-chung-toi','cam-nang','cam-nang/chuan-bi-cham-soc','cam-nang/dong-hanh-nguoi-cao-tuoi','cam-nang/cham-soc-benh-vien','lien-he','faq','chinh-sach-bao-mat','dieu-khoan','not-found']
    page.set_viewport_size({'width':1440,'height':900})
    for route in public:go(page,route);fit(page,route);assert not page.locator('body').evaluate('e=>e.classList.contains("admin-mode")');assert page.locator('main h1,main h2').count()>0
    ok('17 public routes desktop regression');assert not errors,errors;ok('No JavaScript page errors');b.close()
(p/'TEST-REPORT.txt').write_text('Chromium / Playwright; standalone HTML loaded in memory, synthetic data only. Actual OS file navigation, Safari, Edge, backend, auth, notifications NOT RUN.\n'+'\n'.join(results)+'\n',encoding='utf-8')
