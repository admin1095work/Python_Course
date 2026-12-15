import json
from pathlib import Path

def formant_client(client: dict[str, str]) -> str:
    full_name = client["full_name"].strip().split()
    full_name[0] = full_name[0].title()
    full_name[1] = full_name[1].title()
    full_name[2] = full_name[2].title()

    name = "".join([full_name[0], " ", full_name[1][0], ". ", full_name[2][0], "."])

    phone = ""

    for sym in client["phone"]:
        if (sym.isdigit()):
             phone += sym

    phone = "".join(["Тел: +7 (", phone[1:4], ") ", phone[4:7], "-", phone[7:9], "-", phone[9:11]])

    card = client["card"].replace(" ", "")

    card = "".join([("*"*4 + " ")*3, card[12:16]])

    return "".join([name, " | ", phone, " | ", card])

def main():
   data_path = Path(__file__).with_name("clients.json")

   with open(data_path, mode="r", encoding="utf-8") as file:
       clients :list[dict[str, str]] = json.load(file)

       for client in clients:
           print(formant_client(client))

if __name__ == '__main__':
    main()