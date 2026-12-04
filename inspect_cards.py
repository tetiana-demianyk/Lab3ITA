from playwright.sync_api import sync_playwright

URL = "https://rozetka.com.ua/ua/mobile-phones/c80003/preset=smartfon/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(7000)

    print("НАЗВА:", page.title())

    print("\nПОСИЛАННЯ НА ТОВАРИ:")
    links = page.locator("a").all()

    found = 0
    for link in links:
        text = link.inner_text().strip()
        href = link.get_attribute("href") or ""

        if "Мобільний телефон" in text or "/ua/" in href and text:
            print("ТЕКСТ:", text[:180])
            print("ПОСИЛАННЯ:", href)
            found += 1

        if found >= 10:
            break

    print("\nЕЛЕМЕНТИ З НАЗВОЮ ТОВАРУ:")
    elements = page.get_by_text("Мобільний телефон", exact=False)

    print("Кількість:", elements.count())

    if elements.count() > 0:
        print("\nHTML БАТЬКІВСЬКИХ ЕЛЕМЕНТІВ:")
        print(
            elements.first.evaluate("""
            element => {
                let result = [];
                let current = element;
                for (let i = 0; i < 6 && current; i++) {
                    result.push({
                        tag: current.tagName,
                        class: current.className,
                        text: current.innerText?.slice(0, 300)
                    });
                    current = current.parentElement;
                }
                return JSON.stringify(result, null, 2);
            }
            """)
        )

    browser.close()
