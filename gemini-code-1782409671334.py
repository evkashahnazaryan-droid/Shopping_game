# 1. Խանութի ապրանքները (Բառարան - dict)
shop = {
    "iphone": 4000,
    "pizza": 1500,
    "coffee": 800,
    "book": 1200
}

# 2. Քո դատարկ զամբյուղը (Ցուցակ - list) և գները
my_basket = []
bought_prices = []
my_money = 5000

print("🎮 Բարի գալուստ 'Գնումների Մարաթոն': Դու ունես 5000 դրամ:")
print("--------------------------------─")

# 3. Ֆունկցիա, որը հաշվում է մնացորդը (def / return)
def check_balance(money, spent):
    return money - spent

# 4. Անվերջ ցիկլ (while True)
while True:
    print(f"💰 Քո փողը: {my_money} դրամ")
    harc = input("Ի՞նչ ես ուզում գնել (կամ գրիր 'exit' վերջացնելու համար): ")
    
    if harc == "exit":
        break
        
    # 5. Փնտրում ենք ապրանքը (.get())
    price = shop.get(harc, "չկա")
    
    if price == "չկա":
        print("❌ Այդպիսի ապրանք խանութում չկա:")
        continue # 🌟 Ցատկում ենք ցիկլի սկիզբ, որ նորից հարցնի
        
    # 6. Ստուգում ենք փողը (if / else)
    if price > my_money:
        print("😢 Փողդ չի հերիքում այս ապրանքի համար:")
        continue
    else:
        # 7. Ավելացնում ենք զամբյուղի մեջ (append)
        my_basket.append(harc)
        bought_prices.append(price)
        my_money = check_balance(my_money, price) # Օգտագործում ենք ֆունկցիան
        print(f"✅ {harc}-ը ավելացավ զամբյուղում:")
        
    print("--------------------------------─\n")

# 8. Խաղի ավարտ և արդյունքներ (sum, len, for)
print("\n🏁 ԽԱՂԻ ԱՎԱՐՏ 🏁")
total_spent = sum(bought_prices) # Հաշվում ենք ընդհանուր ծախսը (sum)

print(f"🛒 Քո զամբյուղի մեջ կա {len(my_basket)} ապրանք:")

# Ցուցադրում ենք բոլոր գնված ապրանքները (for ... in)
for item in my_basket:
    print(f" 🔹 {item}")

print(f"💵 Ընդհանուր ծախսեցիր: {total_spent} դրամ")
print(f"👛 Մնացորդդ: {my_money} դրամ")