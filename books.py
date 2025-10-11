import requests
from bs4 import BeautifulSoup


response = requests.get("https://books.toscrape.com/")

content_html = response.text
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

# books_title_h3 = soup.find_all("h3")
# Price_tags = soup.find_all("p", class_="price_color")
# prices = []
# for price_tag in Price_tags:
#     price_text = price_tag.get_text().replace("£", ""). replace("Â", "").strip()
#     price_float = float(price_text)
#     prices.append(price_float) 

# for p in prices:
#     # print(f"{p:.2f}") 
#     average_price = sum(prices) / len(prices)
#     print(f"la moyenne des prix: {average_price:.2f}")


# All_pages = []
# for page_num in range(1, 51): 
#     url = f"https://books.toscrape.com/catalogue/page-{page_num}.html"
#     print(f"page {page_num}: {url}")
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, "html.parser")
#     prices_tags = soup.find_all("p", class_="price_color")
#     for price_tag in prices_tags:
#         price_text = price_tag.get_text().replace("Â", "").replace("£", "").strip()
#         price_float = float(price_text)
#         All_pages.append(price_float)
# for p in All_pages:
#     print(f"{p:.2f}") 
    
# average_price = sum(All_pages) / len(All_pages)
# print(f"Moyenne des prix sur {len(All_pages)} livres : {average_price:.2f}") 


def multiplication(value1, value2):
    result_mult = value1 * value2
    return result_mult


result_mult = multiplication(34, 25)
print(result_mult) 


def modulo(value1, value2):
    response = value1 % value2
    return response


response = modulo(8, 5)
print(response)














    

# print(len(books_title_h3)) 

# for h3 in books_title_h3:
    # print(h3.find("a").get("title"))
    # print(h3.a.get("title"))
    # print("--------------------") 







    



# print(f"Le titre de l'onglet est:{title}")

# resultat_nb = soup.strong.get_text(strip=True)
# print(f"le nombre de résultats est de {resultat_nb}")

# warning = soup.div.get_text(strip=True)
# print(f"l'alerte: {warning}")


# premier_livre = soup.a.get_text(strip=True)
# print(f"le premier livre s'appelle {premier_livre}")


# first_book = soup.a.get_text(strip=True)
# print(f"the first book is {first_book}")


print




# with open("test.html", "w") as file:
#     file.write(response.text)



