"""새 기능(⚡ 얀에게 시키기 · 📅 일정 등록) 동작 확인 + 폰 화면 스크린샷
실행: export LD_LIBRARY_PATH=... PLAYWRIGHT_BROWSERS_PATH=... TMPDIR=...
      python3 anda-office/features_test.py
"""
import json, pathlib
from playwright.sync_api import sync_playwright

WS = pathlib.Path("/workspace")
URL = "file://" + str(WS / "downloads/anda_office.html")
DL = WS / "downloads"
OUT = WS / ".tmp/shots"
OUT.mkdir(parents=True, exist_ok=True)

res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        permissions=["clipboard-read", "clipboard-write"])
    pg = ctx.new_page()
    errs = []
    pg.on("dialog", lambda d: d.accept())
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
    pg.goto(URL, wait_until="load")
    pg.wait_for_timeout(500)

    # 지도 탭 스크린샷 (390 폰)
    pg.screenshot(path=str(DL / "anda_office_map_390.png"))

    # 작업실 → 지시 카드
    pg.eval_on_selector_all(".tab", "(els) => els[2].click()")
    pg.wait_for_timeout(400)
    pg.eval_on_selector('.askchip[data-t="블로그 3편 써줘"]', "el => el.click()")
    pg.wait_for_timeout(200)
    res["chip_fills_input"] = pg.input_value("#askInput")

    pg.click("#askSend")
    pg.wait_for_timeout(320)                    # 콘페티가 한창인 순간
    res["confetti_canvas"] = pg.evaluate("document.querySelectorAll('canvas.confetti').length")
    pg.screenshot(path=str(DL / "anda_office_confetti_390.png"))
    pg.wait_for_timeout(900)
    res["toast"] = pg.inner_text("#toast")
    res["toast_shown"] = pg.evaluate("document.getElementById('toast').classList.contains('show')")
    res["clipboard"] = pg.evaluate("navigator.clipboard.readText()")
    res["recent_rows"] = len(pg.query_selector_all("#askRecent .askrow"))
    res["recent_first"] = pg.inner_text("#askRecent .askrow .atxt")
    res["input_cleared"] = pg.input_value("#askInput") == ""
    res["ask_card_shot"] = str(OUT / "ask.png")
    pg.locator("#askCard").screenshot(path=str(OUT / "ask.png"))

    # 일정 등록
    pg.fill("#evTitle", "삼기 케이크체험")
    pg.fill("#evDate", "2026-12-02")
    pg.fill("#evTime", "14:00")
    pg.fill("#evMemo", "오후 · 아이들 일정")
    pg.click("#evAdd")
    pg.wait_for_timeout(500)
    res["my_group_visible"] = pg.is_visible("#myGroup")
    res["my_item_text"] = pg.inner_text("#myEvents .item")
    res["add_href"] = pg.get_attribute("#evGcal a.gcalbtn", "href")
    res["row_href"] = pg.get_attribute("#myEvents a.st", "href")
    res["gcal_btn_visible"] = pg.is_visible("#evGcal a.gcalbtn")
    pg.locator("#planCard").screenshot(path=str(OUT / "plan.png"))

    # 새로고침 후 유지
    pg.reload(wait_until="load")
    pg.wait_for_timeout(500)
    pg.eval_on_selector_all(".tab", "(els) => els[2].click()")
    pg.wait_for_timeout(400)
    res["persist_item"] = pg.inner_text("#myEvents .item")
    res["persist_recent"] = len(pg.query_selector_all("#askRecent .askrow"))

    # 삭제 → 그룹 숨김
    pg.click("#myEvents .item button[data-del]")
    pg.wait_for_timeout(300)
    res["after_delete_hidden"] = not pg.is_visible("#myGroup")

    # 작업실 전체 모습
    pg.evaluate("window.scrollTo(0,0)")
    pg.wait_for_timeout(200)
    pg.screenshot(path=str(DL / "anda_office_work_390.png"), full_page=True)

    # 배지 시트에서 지시 카드로 이동
    pg.eval_on_selector_all(".tab", "(els) => els[0].click()")
    pg.wait_for_timeout(400)
    pg.eval_on_selector('.badge[data-part="chief"]', "el => el.click()")
    pg.wait_for_timeout(600)
    res["sheet_has_jump"] = pg.query_selector_all("#sheetBody [data-jump]").__len__()
    pg.click('#sheetBody [data-jump="ask"]')
    pg.wait_for_timeout(1400)
    res["jump_to_work"] = pg.is_visible("#view-work")
    res["jump_focus"] = pg.evaluate("document.activeElement && document.activeElement.id")

    res["errors"] = errs
    pg.evaluate("localStorage.clear()")
    ctx.close()
    b.close()

print(json.dumps(res, ensure_ascii=False, indent=1))
