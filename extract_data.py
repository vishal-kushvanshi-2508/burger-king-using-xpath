
import os

from lxml import html, etree
import json


def read_html_content(file_name):
    current_working_dir = os.getcwd()
    file_path = f"{current_working_dir}/{file_name}"
    with open(file_path, "r", encoding='utf-8') as f :
        html_content = f.read()
    return html_content


#
def extract_data_from_html(html_content):
    burger_list = []
    tree = html.fromstring(html_content)
    ## list of HTML element objects which is matching with h1 tag.
    product_name = tree.xpath("//section[@class='banner-section']//h1")[0].text
    product_image = tree.xpath("//section[@class='banner-section']//img/@src")[0]
    state = tree.xpath("//section[@class='storelocator-default']//div[@class='info-text']//a/@data-track-event-state")[0]
    city = tree.xpath("//section[@class='storelocator-default']//div[@class='info-text']//a/@data-track-event-city")[0]

    branches = []
    input_value = tree.xpath("//input[@class='mapInfoWindowContentJsonEncoded']/@value")
    data = json.loads(input_value[0])
    for outlet in data:
        outlet_tree = html.fromstring(outlet)
        address = outlet_tree.xpath("//div[@class='info-window-item']/text()")
        branch_location =   f"{address[0]}{address[1]}{address[2]}"
        phone = outlet_tree.xpath("//div[contains(text(),'+')]/text()")
        phone_no = phone[0].replace("\n ", "")
        branches.append( {"address" : branch_location, "phone_no" : phone_no} )
    # print(branches)

    product_detail = {
        "product_name" : product_name,
        "product_image" : product_image,
        "city" : city,
        "state" : state,
        "branches" : branches
    }
    burger_list.append(product_detail)
    return burger_list











#  ## method 2 for extract data
#
# def extract_data_from_html(html_content):
#     burger_list = []
#     tree = html.fromstring(html_content)
#     store_info  = tree.xpath("//section[@class='storelocator-default']//div[@class = 'store-info-box']")
#     # print(store_info )
#     for data in store_info :
#         product_name = data.xpath("string(.//a[@class='btn btn-website']/@data-track-event-business-name)")
#         print("web side link : ", product_name)
#         store_data = data.xpath("string(.//a[@class='btn btn-website']/@onclick)")
#         store_id = store_data.split(",")[-1].strip(")")
#         print("web side link : ", store_id)
#         website_link = data.xpath("string(.//a[@class='btn btn-website']/@href)")
#         print("web side link : ", website_link)
#         city = data.xpath("string(.//a[@class='btn btn-website']/@data-track-event-city)")
#         print("web side link : ", city)
#         state = data.xpath("string(.//a[@class='btn btn-website']/@data-track-event-state)")
#         print("web side link : ", state)
#         phone_no = data.xpath("string(.//a[@class='btn btn-call']/@href)").split(":")[1]
#         print("web side link : ", phone_no)
#         # / html / body / section[2] / div / div[1] / div[2] / div / div[2] / ul / li[6] / a[1]
#
#
#         # for link in webside_link:
#         #     html_content = etree.tostring(link, encoding="unicode")
#         #     print("html content ; ",html_content)
#
#         break
