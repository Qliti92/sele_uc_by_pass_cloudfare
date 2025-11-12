from seleniumbase import SB

with SB(uc=True, test=True, window_size="300,900") as sb:
    url = "https://visa.vfsglobal.com/vnm/vn/deu/login"
    sb.activate_cdp_mode(url)
    sb.sleep(10)
    sb.cdp.press_keys('[formcontrolname="username"]', "your_email@example.com")
    sb.sleep(2)
    sb.cdp.press_keys('#password', "value@123")
    sb.sleep(5)
    sb.cdp.click('button:contains("Sign In")')


    # sb.cdp.gui_click_element("#turnstile-widget div")
    # sb.wait_for_element_absent("input[disabled]")
    sb.sleep(200)
