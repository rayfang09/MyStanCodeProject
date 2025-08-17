"""
File: webcrawler.py
Name: Ray
--------------------------
This file collects more data from
https://www.ssa.gov/oact/babynames/decades/names2010s.html
https://www.ssa.gov/oact/babynames/decades/names2000s.html
https://www.ssa.gov/oact/babynames/decades/names1990s.html
Please print the number of top200 male and female on Console
"""

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def main():
    for year in ['2010s', '2000s', '1990s']:
        print('-'*27)
        print(year)

        driver = webdriver.Chrome()

        driver.get('https://www.ssa.gov/oact/babynames/decades/names' + year + '.html')
        try:
            element_present = EC.presence_of_element_located((By.ID, 'specific-element-id'))
            WebDriverWait(driver, 5).until(element_present)
        except TimeoutException:
            print("Timed out waiting for page to load")

        # Get the entire HTML content of the page
        html = driver.page_source
        soup = BeautifulSoup(html, features="html.parser")

        male_total, female_total = 0, 0
        for tr in soup.select('tbody > tr'):
            tds = tr.find_all('td')
            if len(tds) < 5:  # 不加這個會一直出錯 因為有可能跑到不是我要的tr
                continue
            count_text = tds[2].get_text(strip=True)
            count_text2 = tds[4].get_text(strip=True)
            clean = count_text.replace(',', '')
            clean2 = count_text2.replace(',', '')
            male_total += int(clean)
            female_total += int(clean2)
        print(f"Male Number: {male_total}")
        print(f"Female Number: {female_total}")

        driver.quit()


if __name__ == '__main__':
    main()
