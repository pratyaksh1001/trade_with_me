import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from pprint import pprint

def scrape_news(topic):
    driver = webdriver.Edge()
    driver.get("https://timesofindia.indiatimes.com")
    #time.sleep(2)
    search_button=driver.find_element(By.CLASS_NAME,"OG1TB")
    maybe_later_btn = driver.find_element(By.ID, "grx_cp_laterBtn")
    maybe_later_btn.click()
    try:
        search_button.click()
        search_field=driver.find_element(By.ID,"searchField")
        search_field.send_keys(topic)

        search_res_send=driver.find_element(By.CLASS_NAME,"submit")
        time.sleep(3)
        #WebDriverWait(driver,10).until(expected_conditions.element_to_be_clickable(search_res_send))
        search_res_send.click()
    except:
        print("error occurred during searching")
        return Exception("error occurred during searching")
    try:
        time.sleep(3)
        results=driver.find_elements(By.CLASS_NAME,"uwU81")
        results=[i.text for i in results]
        #print(results)
        driver.quit()
        return results
    except:
        results=driver.find_elements(By.TAG_NAME,"p")
        results=[i.text for i in results]
        #print(results)
        driver.quit()
        return results


