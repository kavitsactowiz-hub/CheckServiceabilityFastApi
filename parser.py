from curl_cffi import requests
from config import *
import json
import jmespath


def check_Blinkit_service(add_data):
    params = {
        'query': add_data.get("add"),
        'lat': '28.413333',
        'lng': '77.072833',
        'session_token': '3550dba4-aba1-43ac-b1af-3f2a07e578d2',
    }
    response = requests.get(AUTO_SUGGEST_BLIKIT,headers=headers,  params=params, impersonate="chrome120")
    if response.status_code == 200:
        json_data = (response.json()).get("ui_data")
        if json_data:
            for data in json_data.get('suggestions'):
                title = data.get('title').get("text")
                subtitle = data.get('subtitle').get("text")
                place_id =  data.get('meta').get("place_id")
                session_token = data.get('meta').get("session_token")
                break
            
            response = requests.get(
                f'https://blinkit.com/location/info?place_id={place_id}&title={title}&description={subtitle}&is_pin_moved=false&session_token={session_token}',
                headers=headers,
                impersonate="chrome120"
            )
            if response.status_code == 200:    
                serviceable = (response.json()).get("is_serviceable")
                return serviceable
            else:
                return response.status_code
        else:
            return "jsondata is not available"
    else:
        return response.status_code
        
def check_Swiggy_service(add_data):
    headers = {
        '__fetch_req__': 'true',
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'content-type': 'application/json',
        'origin': 'https://www.swiggy.com',
        'platform': 'dweb',
        'pragma': 'no-cache',
        'priority': 'u=1, i',
        'referer': 'https://www.swiggy.com/',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Mobile Safari/537.36',
        'user-id': '0',
        # 'cookie': 'versionCode=1200; deviceId=s%3Abd18a40d-034c-4c14-96de-74f2879b6b6c.kRMhHgB5j%2F%2BZ88bXN4ygEzo4oakd0nY6kDiUq46CHYI; tid=2b1dfed6-c227-4982-b71c-9aadf35f8f74; platform=web; statusBarHeight=0; bottomOffset=0; genieTrackOn=false; isNative=false; openIMHP=false; __SW=r1traaIA_d9cfYi_kEmObnNLtPr86MSI; _device_id=bcdb0a1a-8903-2f92-339d-487aa3f6ccd5; _swuid=bcdb0a1a-8903-2f92-339d-487aa3f6ccd5; addressId=s%3A.4Wx2Am9WLolnmzVcU32g6YaFDw0QbIBFRj2nkO7P25s; _gcl_au=1.1.1635506037.1779795656; _gid=GA1.2.1848951293.1779795657; fontsLoaded=1; _guest_tid=eyJLSUQiOiIyIiwiYWxnIjoiSFMyNTYiLCJ0eXAiOiJKV1QifQ.eyJleHAiOjE3Nzk4NjEyNzgsImlhdCI6MTc3OTg1NzY3OCwic2Vzc2lvbl9kYXRhIjoiWTRXT1hFdDFVNU51WEJJeDk0RXp4N1dEWkZiSDhIWTZ1ZFdzcGpoczF3TkY3TkQvUWE0WlhWeUdTZ0h2L01yYmZQTENSd1hqV2pJb0FGdWhhVnoxRlFodU5mcU5Xc0d1a0dESW85Q3FPOG0reWtpelExVy9UbEtockd5bS9YL0xVY3U3b1loVWtUNEJwcFdYeXNnV3dkYzJkVGpvSEZiNjFmM3FGT0plMGM0U1NKSlBLbVh5MkVJUUtnb1pnQW0zY3lzaGIxc2tpU2ZCc1Z4YUlXWFRFZz09Iiwic2lkIjoicmt5OTE0ODBlYTgtNmM3NS00OGJmLWI4NmQtNzNlMTFlYTQzIiwic3ViIjoiYTJjYzMwOTgtZWVjMi00NTU4LTlmOGEtMGMwMTk1MmUzZGM5IiwidXNlcl9pZCI6IjAifQ.wm3cNRfiorYz1GRD_luF4lwN3GbWFdiukzzga-jEoLc; _sid=rky91480ea8-6c75-48bf-b86d-73e11ea43; application_name=; category=; x-channel=; x-xid=; x-theme=; AMP_TOKEN=%24NOT_FOUND; sid=s%3Arky91480ea8-6c75-48bf-b86d-73e11ea43.rULW3njxsGhXmqrL1eSnOdKMfECWJ2PD6wkhEUIFMGg; subplatform=mweb; ally-on=false; strId=; lat=s%3A23.0276.iR0cFT7drHo1UNq4sL%2FxncsA%2FToHB5FAS5Ze7PqV4H8; lng=s%3A72.5871.JI6Il5zv9E0zf4xe0NSQLOO8W%2F4B3jkMZ8o4GvN0nUw; address=s%3A.4Wx2Am9WLolnmzVcU32g6YaFDw0QbIBFRj2nkO7P25s; LocSrc=s%3AswgyUL.Dzm1rLPIhJmB3Tl2Xs6141hVZS0ofGP7LGmLXgQOA7Y; _fbp=fb.1.1779858111637.174310344654279905; _ga_8N8XRG907L=GS2.1.s1779858110$o1$g0$t1779858112$j58$l0$h0; _ga_0XZC5MS97H=GS2.1.s1779858111$o1$g0$t1779858112$j59$l0$h0; _ga_VEG1HFE5VZ=GS2.1.s1779858111$o1$g0$t1779858112$j59$l0$h0; _ga_1XHE8JHE6J=GS2.1.s1779858946$o2$g1$t1779859149$j60$l0$h0; _ga_X3K3CELKLV=GS2.1.s1779857693$o6$g1$t1779859149$j60$l0$h0; _gat_0=1; userLocation={%22lat%22:23.0276%2C%22lng%22:72.5871%2C%22address%22:%22%22%2C%22area%22:%22%22%2C%22showUserDefaultAddressHint%22:false}; _ga=GA1.1.640340407.1778056443; _ga_YE38MFJRBZ=GS2.1.s1779857680$o3$g1$t1779859156$j54$l0$h0; _ga_34JYJ0BCRN=GS2.1.s1779857680$o3$g1$t1779859156$j54$l0$h0; aws-waf-token=d801d198-93b9-4610-8246-97efc9e01478:BQoAuNglLtYHAAAA:bpN+I+K4dB6B1K1in36QTyTwtpMCAmjDBJQETPOYCIykCXwT7jhRZyzkcc/VS+0o9+aruHJjg3RD96VAFR1MjRpx+gbNSsuEq1AfvueCv5FcFoOUNQlM0dnpkkOvVs4J3PbJpeJkoYRTXY18MCcgnoztSU62hIqoF90gXp904aja2tqLVVltOjpGM9MsvbEXcrnZR4rdRPScHGGalCH6+FggijYXz/f332AzALJ7mcrgiHuCpxEoBWqPR2W7qRMAQq2GVvQ=',
    }

    json_data = {
    'input': add_data.get("add"),
    'types': [],
    '_csrf': 'Vuxe9Sq28jmy-F6vRV3VcTDs2a6oTdaRUk7jJpko',
    }
    response = requests.post('https://www.swiggy.com/dapi/misc/place-autocomplete', headers=headers, impersonate="chrome120", json=json_data)
    if response.status_code == 200:
        place_id = jmespath.search("data[0].place_id",response.json())
        # print("place_id------------",place_id)
        if place_id:
            json_data = {
                'place_id': place_id,
                '_csrf': 'bRdOYNgd3cOH-rwx6fHF115WWjOw4QYeg_FmbbqU',
            }
            response = requests.post('https://www.swiggy.com/mapi/misc/address-recommend',  headers=headers, impersonate="chrome120", json=json_data)
            if response.status_code == 200:
                location = jmespath.search("data[0].geometry.location",response.json())
                # print("location------------",location)
                if location:
                    params = {
                        'offset': '0',
                        'is-seo-homepage-enabled': 'true',
                        'lat': location.get("lat"),
                        'lng': location.get("lng"),
                        'carousel': 'true',
                        'third_party_vendor': '1',
                    }

                    response = requests.get('https://www.swiggy.com/mapi/restaurants/list/v5', params=params, headers=headers, impersonate="chrome120")
                    if response.status_code == 200:
                        communication = jmespath.search("data.communication",response.json())
                        # print("communication---------",communication)
                        if communication:
                            return False
                        else:
                            return True  
                    else:
                        return response.status_code
                else:
                    return "latitude and longitude is not available"
            else:
                return response.status_code  
        else:
            return "place_id is not available"
    else:
        return response.status_code
                                              

def check_Zomato_service(add_data):
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'content-type': 'application/json',
        'pragma': 'no-cache',
        'priority': 'u=1, i',
        'referer': 'https://www.zomato.com/ahmedabad/restaurants',
        'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Mobile Safari/537.36',
        'x-zomato-csrft': 'c51f168a4e9dbff7d8516065986e5345',
        # 'cookie': 'fre=0; rd=1380000; zl=en; fbtrack=bfe7aa6a2024e8f35d04310bb335c49f; _gcl_au=1.1.2058244859.1775637091; _fbp=fb.1.1775637092391.773793203672654495; _gid=GA1.2.187438165.1779773751; uspl=true; fbcity=11; ltv=11; lty=11; locus=%7B%22addressId%22%3A0%2C%22lat%22%3A23.042662%2C%22lng%22%3A72.566729%2C%22cityId%22%3A11%2C%22ltv%22%3A11%2C%22lty%22%3A%22city%22%2C%22fetchFromGoogle%22%3Afalse%2C%22dszId%22%3A3720%2C%22fen%22%3A%22Ahmedabad%22%7D; PHPSESSID=b40fe246c97b6a3a4ee75b9ae5294456; csrf=c51f168a4e9dbff7d8516065986e5345; ak_bmsc=33C5845E02722128FE258CC56395EB07~000000000000000000000000000000~YAAQJRzFF+BcjVCeAQAAqt0GaB/hednboiKRn/Ivr99FCpna3KITer3NpqwJcwkPQ0e/4TMPMHSzn5ikmYXBfaFnYUxziV58gjiJ0ZdF57XnhsV6yLssLlmkAoonJIzqCHJoTiNqEDU7kXaj+1+NY/2PlIrLPRCc9TQWto4c+E66krTRnQJF8bajyAVAQ9/PopgqLaywi2i0XUhpqobJ4LN+p3o2mshYvPRBB4mzRHgwp4oEvOxTrwZq3lxQxrk0b8iZjF2Fe9jOTSbzc/KpwgUUOUMZPDODZ5l2CDdH74Ps6J6AN6Av72xmoTZbYpncdQUTt+gF23Un+95Yojhi+3Yy8oLUkjmGkDIKeYrP7Fl/ZWjA0j1crZNMJnpUnkBQm2cwRMSaEFu/dC/3EQ==; _abck=3A4FDC02229F3C801120CF9CA61D20BA~-1~YAAQJRzFFz/Dj1CeAQAA7O8IaA9udchNoH+Qq6cbNIjhSWJC6pfnatvV2yesnGFK7cd2/ENeBE3x+xnTbLRwcS4lJzic3T+NceNtxEtukVTrKd6b+cDZZFCAUixrdwfbPycb4/76HsElMdrDkI61+9rTs1z3BiTrNkXwSFC9iF1Zu9zeS9APcUpjE+5w7f/M3ETURzTeo2ZrUya6hUvID0hemc1vnqzBDQg9H23SIwVOfOp2BI+WK/6lwjZFIa1xTfdgffU5iPWQEr8EykQIVeelTlSk3tq+7E7aYhzV766mVpJNsck9T0Qd1M2sRcG+z5SMdhiXrDO+JBnPcWtDhmplIwhP4VpDAi2G+QCoILmB1AfL3VFIrCoIRD9GE64Zjb2D++peMWPtUg+HEzSp8KEgHHaMU82BzyuNlmIawIHAZiDt26/Duxyp8C4YLig7s134l3fJzxB9Ph6SPJyA49vsfWw=~-1~-1~-1~-1~-1; _gat_global=1; _gat_city=1; _gat_country=1; _ga_2XVFHLPTVP=GS2.1.s1779861697$o7$g1$t1779861900$j18$l0$h0; _ga=GA1.1.1672062235.1775637091; g_state={"i_l":0,"i_ll":1779861900435,"i_b":"arzMEco6yX10RM2qzVRTtYT48GjKpAJTdErECW3Q1c0","i_e":{"enable_itp_optimization":0},"i_et":1779773753255}; _ga_2NKE6R5GNY=GS2.2.s1779861697$o6$g1$t1779861900$j37$l0$h0; _ga_X6B66E85ZJ=GS2.2.s1779861697$o6$g1$t1779861900$j37$l0$h0; disableOpenApp=true; noamc=true; AWSALBTG=r+hLUnwj3NbibmuCDIprq+FcPyD0KXS0/9o0hzX2VJua6xHaV8yVlo40Bl06vBOeXn48XlDBqyZSP+t/KaoGrU/RZJYPgz9cn45ZDS0k5WhSyUuGyt8Tw5ca5jPA2m8iDql+QoP/FpGcVhNHHDJN+4I/qjvyg8Eau3CMHCkxVhE2; AWSALBTGCORS=r+hLUnwj3NbibmuCDIprq+FcPyD0KXS0/9o0hzX2VJua6xHaV8yVlo40Bl06vBOeXn48XlDBqyZSP+t/KaoGrU/RZJYPgz9cn45ZDS0k5WhSyUuGyt8Tw5ca5jPA2m8iDql+QoP/FpGcVhNHHDJN+4I/qjvyg8Eau3CMHCkxVhE2; _dd_s=rum=2&id=e738afdc-5652-4b56-8227-fa598de0ea17&created=1779861696875&expire=1779862811525',
    }

    params = {
        'q': add_data.get("add"),
        'lat': '23.0426620000000000',
        'lon': '72.5667290000000000',
    }

    response = requests.get('https://www.zomato.com/webroutes/location/search', params=params, headers=headers, impersonate="chrome120")
    if response.status_code == 200:
        json_response = response.json()
        location = json_response["locationSuggestions"][0]
        if location.get("place"):
            place = location["place"]
        else:
           place = {
            "place_id" : 0,
            "place_type" : None,
            "place_name" : None,
            "cell_id" :None
           }
        # create params dynamically
        params = {
            "lat": location["entity_latitude"],
            "lon": location["entity_longitude"],
            "entity_id": location["entity_id"],
            "entity_type": location["entity_type"],
            "userDefinedLatitude": location["entity_latitude"],
            "userDefinedLongitude": location["entity_longitude"],
            "placeId": place["place_id"],
            "placeType": place["place_type"],
            "placeName": place["place_name"],
            "cellId": place["cell_id"],
            "addressId": 0,
            "isOrderLocation": location["is_order_location"],
            "forceEntityName": location["entity_name"],
            "res_id": 0,
            "pageType": "search",
            "persist": "true"
        }

        response = requests.get(
            "https://www.zomato.com/webroutes/location/get",
            params=params,
            headers=headers,
            impersonate="chrome120"
        )

        if response.status_code == 200:
            return (response.json()).get("locationDetails").get("o2Serviceable")
        else:
            return response.status_code 
    else:
        return response.status_code    