
import json

dict_data = {
    "name":"Mohammed Haaris",
    "role":"Software Engineer AI Applied",
    "skiils":["Python", "LLM", "React.js"]
}

y = json.dumps(dict_data)
print(y)

fetch_name = dict_data["name"]
skills = dict_data["skiils"][0]
print(fetch_name)
print(skills)


def show_my_name(string):
    print("My name is :", string) 