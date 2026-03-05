import streamlit as st
import random

# =========================
# SESSION STATE SETUP
# =========================
if "player" not in st.session_state:
    st.session_state.player = {
        "name": "Player1",
        "avatar": "",
        "color": "",
        "points": 0,
        "coins": 100
    }

if "completed_lessons" not in st.session_state:
    st.session_state.completed_lessons = []

# Page system
if "page" not in st.session_state:
    st.session_state.page = "character"

player = st.session_state.player
# =========================
# CHARACTER CREATION
# =========================

def create_character_page():
    st.title("🎨 Create Your Character")

    player["name"] = st.text_input("Choose your character name:", player["name"])

    avatar = st.selectbox(
        "Choose an avatar:",
        ["🧑", "👩", "🧒", "🦊", "🐼"]
    )
    player["avatar"] = avatar

    player["color"] = st.text_input("Favorite color:", player["color"])

    if st.button("Start Game 🚀"):
        st.session_state.page = "main"

def get_level(points):
    if points < 50:
        return "Beginner Investor"
    elif points < 120:
        return "Money Builder"
    elif points < 200:
        return "Wealth Creator"
    else:
        return "Finance Master"

# =========================
# MAIN MENU
# =========================

def main_menu_page():

    st.title("💰 Project $")

    st.write(f"{player['avatar']} {player['name']}")
    st.write(f"⭐ {player['points']} XP")
    st.write(f"🪙 {player['coins']} Coins")

    level = get_level(player["points"])
    st.write(f"🏅 Level: {level}")

    st.progress(min(player["points"] / 200, 1.0))

    st.subheader("📚 Finance Lessons")

    col1, col2 = st.columns(2)

    if col1.button("💼 Earning Money"):
        st.session_state.page = "earning"

    if col2.button("🛒 Saving Money"):
        st.session_state.page = "saving"

    col3, col4 = st.columns(2)

    if col3.button("💳 Credit Card Game"):
        st.session_state.page = "credit_game"

    if col4.button("📈 Investing Lab"):
        st.session_state.page = "investing"

    col5, col6 = st.columns(2)

    if col5.button("🏙 Service City"):
        st.session_state.page = "services"

    if col6.button("🎨 Edit Character"):
        st.session_state.page = "character"
# =========================
# EARNING MONEY
# =========================

def earning_money():

    st.title("💼 EARNING MONEY LESSON")

    if "earn_step" not in st.session_state:
        st.session_state.earn_step = 1
        st.session_state.correct = 0

    step = st.session_state.earn_step

    # STEP 1
    if step == 1:
        st.write("You are 13 years old and want to earn money.")
        st.write("What is the BEST way to earn money?")

        choice = st.radio(
            "Choose one:",
            [
                "Babysit for your neighbors' children",
                "Do community service",
                "Take money from your parents"
            ]
        )

        if st.button("Submit Choice"):
            if choice == "Babysit for your neighbors' children":
                st.success("Great choice!")
                st.write("You earned $20 as your salary!")
                player["points"] += 10
                player["coins"] += 5
            elif choice == "Do community service":
                st.warning("Not ideal.")
                player["points"] += 3
            else:
                st.error("Wrong choice.")

            st.session_state.earn_step = 2

    # STEP 2
    elif step == 2:
        st.subheader("📊 EARNING BASICS + WORDBANK")
        st.write("""
Revenue → money made from selling goods or services  
Expense → money spent running the business  
Profit → money made after expenses are subtracted  
Loss → when expenses are more than revenue  
Income → money received  
Employee → someone who works for money  
Employer → person who provides jobs  

Profit Formula: Revenue - Expenses
        """)
        if st.button("Start Story Mode"):
            st.session_state.earn_step = 3

    # STEP 3
    elif step == 3:
        st.subheader("📖 STORY MODE")
        st.write("""
WORD BANK: 
Revenue → money made from selling goods or services  
Expense → money spent running the business  
Profit → money made after expenses are subtracted  
Loss → when expenses are more than revenue  
Income → money received  
Employee → someone who works for money  
Employer → person who provides jobs  
Profit Formula: Revenue - Expenses
        """)

        business = st.text_input("You start a small business. What do you sell?")
        revenue = st.text_input("10 customers pay you $25 each. What is your revenue? (Enter number only)")
        after_expenses = st.text_input("You spend $50 on supplies. How much money do you have after expenses?")
        profit = st.text_input("Did you make PROFIT or a LOSS?")
        income = st.text_input("What is the money you earn from customers called?")
        employee = st.text_input("You hire your friend and pay her part of the business. What is she called?")
        employer = st.text_input("If you hire someone, what are YOU called?")

        if st.button("Submit Story Answers"):
            correct = 0
            if revenue.strip() == "250": correct += 1
            if after_expenses.strip() == "200": correct += 1
            if profit.lower().strip() in ["profit", "a profit"]: correct += 1
            if income.lower().strip() in ["income", "revenue"]: correct += 1
            if employee.lower().strip() == "employee": correct += 1
            if employer.lower().strip() == "employer": correct += 1

            points_earned = correct * 7
            coins_earned = correct * 3

            player["points"] += points_earned + 15  # bonus
            player["coins"] += coins_earned + 7

            st.subheader("📊 BUSINESS SUMMARY")
            st.write(f"""
You sold {business}.  
You earned {revenue}.  
You had {after_expenses} after expenses.  
Your business had a {profit}.  
That money is your {income}.  

You answered {correct}/6 correctly.
            """)

            st.success(f"🏆 +{points_earned} points")
            st.success(f"🪙 +{coins_earned} coins")
            st.success("🎉 Bonus +15 points, +7 coins!")

            st.session_state.earn_step = 4

    # STEP 4
    elif step == 4:
        st.success("Lesson Complete!")
        if st.button("Return to Main Menu"):
            st.session_state.earn_step = 1
            st.session_state.page = "main"

# =========================
# SAVING MONEY
# =========================

def saving_money():

    st.title("🛒 SAVING MONEY SIMULATION")

    if "save_step" not in st.session_state:
        st.session_state.save_step = 1
        st.session_state.cart = []
        st.session_state.correct = 0

    inventory = {
        "🍎 Apples; $5.50": 5.50,
        "🥪 Bread; $2.50": 2.50,
        "🥛 Milk; $3.00": 3.00,
        "🧀 Cheese; $4.50": 4.50,
        "🍪 Cookies $7.00": 7.00,
    }

    user_cash = 10.00
    cart = st.session_state.cart
    step = st.session_state.save_step

    # SHOPPING STEP
    if step == 1:
        remaining = user_cash - sum(inventory[item] for item in cart)
        st.write(f"Try to stay in budget! 💵 Money Available: ${remaining:.2f}")

        choice = st.selectbox("Choose an item to add:", list(inventory.keys()))
        if st.button("Add to Cart"):
            price = inventory[choice]
            if remaining - price >= 0:
                cart.append(choice)
                st.success(f"Added {choice}")
            else:
                st.error("You don’t have enough money.")
                player["points"] -= 3

        if st.button("Finish Shopping"):
            st.session_state.save_step = 2

    # SUMMARY STEP
    elif step == 2:
        total = sum(inventory[item] for item in cart)
        st.subheader("🧾 SHOPPING SUMMARY")
        st.write(f"Items Bought: {cart}")
        st.write(f"Total Spent: ${total:.2f}")

        if total <= user_cash:
            st.success("You stayed within budget!")
            player["points"] += 10
            player["coins"] += 5
        else:
            st.error("You overspent.")

        if st.button("Continue to Reflection Questions"):
            st.session_state.save_step = 3

    # REFLECTION STEP
    elif step == 3:
        st.subheader("Reflection Questions")
        correct = 0

        q1 = st.text_input("1. What is one reason you need to save your money?")
        q2 = st.radio(
            "2. Main difference between credit and debit?",
            [
                "Credit uses borrowed money, debit uses your bank money",
                "Debit builds credit score",
                "Credit takes money directly from checking account"
            ]
        )
        q3 = st.radio(
            "3. A _____ is a plan for spending and saving.",
            ["Schedule", "Cost", "Budget", "Allowance"]
        )
        q4 = st.radio(
            "4. What happens if you spend more money than you have?",
            ["Nothing", "You may go into debt", "You earn extra money"]
        )

        if st.button("Submit Answers"):
            if len(q1.strip()) > 5: correct += 1
            if q2 == "Credit uses borrowed money, debit uses your bank money": correct += 1
            if q3 == "Budget": correct += 1
            if q4 == "You may go into debt": correct += 1

            player["points"] += correct * 5
            player["coins"] += correct * 3

            st.success(f"You got {correct}/4 correct!")
            st.success(f"+{correct * 5} points")
            st.success(f"+{correct * 3} coins")

            st.session_state.save_step = 4

    # FINAL STEP
    elif step == 4:
        if st.button("Return to Main Menu"):
            st.session_state.save_step = 1
            st.session_state.cart = []
            st.session_state.page = "main"

# =========================
# CREDIT CARD GAME
# =========================

def credit_card_game():

    st.title("💳 Credit Card Survival Challenge")
    st.subheader("🎯 Your Goal")

    st.write("""
You are managing your first credit card for **6 months**.

Your goal is to:
• Keep your **credit score high**
• Keep your **balance low**
• Avoid too much **interest**

### Actions you can take each month:
🛍 **Buy Something** → increases your balance  
💵 **Pay $15** → lowers balance and improves your credit score  
📅 **End Month** → interest and random events happen                                                     
💰 **Paid Interest** → when you have money left in your balance and you end the month, you will have paid interest

### Tips
• Try not to use too much of your credit limit  
• Always make payments when you can  
• High balances hurt your credit score
""")

    if "cc_month" not in st.session_state:
        st.session_state.cc_month = 0
        st.session_state.cc_balance = 0
        st.session_state.cc_score = 650
        st.session_state.cc_limit = 500
        st.session_state.cc_apr = 0.20

    month = st.session_state.cc_month
    balance = st.session_state.cc_balance
    score = st.session_state.cc_score
    limit = st.session_state.cc_limit
    apr = st.session_state.cc_apr

    st.subheader("📊 Current Status")
    st.write(f"Month: {month}/6")
    st.write(f"Balance: ${balance:.2f}")
    st.write(f"Credit Score: {score}")
    st.write(f"Credit Utilization: {(balance/limit)*100:.0f}%")

    if month >= 6:
        st.subheader("🏁 Final Results")
        if score >= 600 and balance < 100:
            st.success("🏆 You mastered credit management!")
            player["points"] += 50
            player["coins"] += 20
        else:
            st.warning("💥 You survived, but your credit needs improvement.")
            player["points"] += 20
            player["coins"] += 10

        st.write(f"⭐ Points: {player['points']}")
        st.write(f"🪙 Coins: {player['coins']}")

        if st.button("Return to Menu"):
            st.session_state.cc_month = 0
            st.session_state.cc_balance = 0
            st.session_state.cc_score = 650
            st.session_state.page = "main"
        return

    col1, col2, col3 = st.columns(3)
    if col1.button("🛍 Buy Something ($20)"):
        st.session_state.cc_balance += 20
        player["points"] += 2
        st.success("Purchase added. +2 points")

    if col2.button("💵 Pay $15"):
        payment = min(15, balance)
        st.session_state.cc_balance -= payment
        if payment > 0:
            st.session_state.cc_score += 5
            player["points"] += 3
            st.success("Payment made. Credit score increased!")

    if col3.button("📅 End Month"):
        st.session_state.cc_month += 1
        if st.session_state.cc_balance > 0:
            interest = st.session_state.cc_balance * (apr / 12)
            st.session_state.cc_balance += interest
            st.session_state.cc_score -= 3
            st.warning(f"Interest added: ${interest:.2f}")

        event = random.choice(["none", "car", "bonus", "late"])
        if event == "car":
            st.error("🚗 Car repair! +$40 charge.")
            st.session_state.cc_balance += 40
            st.session_state.cc_score -= 10
        elif event == "bonus":
            st.success("💰 Cashback bonus! -$10 balance.")
            st.session_state.cc_balance = max(0, st.session_state.cc_balance - 10)
            st.session_state.cc_score += 5
        elif event == "late":
            st.error("⏰ Late fee! +$25 charge.")
            st.session_state.cc_balance += 25
            st.session_state.cc_score -= 20

# =========================
# INVESTING PAGE
# =========================

def investing_page():

    st.title("📈 Investing Lab")

    if "invest_money" not in st.session_state:
        st.session_state.invest_money = 100
        st.session_state.invest_round = 1

    money = st.session_state.invest_money
    round_num = st.session_state.invest_round

    st.subheader("📊 Investment Portfolio")

    st.write(f"💰 Current Money: ${money:.2f}")
    st.write(f"📅 Round: {round_num}/5")

    st.progress(min(round_num / 5, 1.0))

    if round_num > 5:

        st.subheader("🏁 Investing Results")

        final_money = st.session_state.invest_money

        st.write(f"Final Portfolio Value: ${final_money:.2f}")

        if final_money >= 140:
            st.success("🏆 Excellent investor!")
            player["points"] += 30

        elif final_money >= 100:
            st.info("👍 Solid investing!")
            player["points"] += 15

        else:
            st.warning("📉 Investing can be risky!")

        if st.button("Return to Menu"):
            st.session_state.invest_money = 100
            st.session_state.invest_round = 1
            st.session_state.page = "main"

        return

    st.write("""
Investing means using money to try to grow it.

Low Risk = safer growth  
High Risk = bigger gains or losses
""")

    choice = st.radio(
        "Choose your investment:",
        [
            "Government Bond (Low Risk)",
            "Company Stock (Medium Risk)",
            "Startup (High Risk)"
        ]
    )

    if st.button("Invest"):

        if "Bond" in choice:
            change = 0.05

        elif "Stock" in choice:
            change = random.choice([0.10, -0.08, 0.05])

        else:
            change = random.choice([0.25, -0.20])

        profit = money * change
        st.session_state.invest_money += profit
        st.session_state.invest_round += 1

        if change > 0:
            st.success(f"You gained ${profit:.2f} ({int(change*100)}%)")
            player["points"] += 15
            player["coins"] += 5
        else:
            st.error(f"You lost ${abs(profit):.2f} ({int(abs(change)*100)}%)")

# =========================
# SERVICE CITY GAME
# =========================

def service_city_game():

    st.title("🏙️ Welcome to Service City!")

    if "svc_round" not in st.session_state:
        st.session_state.svc_round = 1
        st.session_state.svc_money = 0
        st.session_state.svc_correct = 0

    round_num = st.session_state.svc_round
    money = st.session_state.svc_money

    # TEACH ROUND
    if round_num == 1:
        st.subheader("📚 What is a Service?")
        st.write("""
A service is something someone DOES for you.

Goods = physical products you can hold  
Services = actions people perform
        """)
        st.write("""
Types of Services:
• Personal (haircuts, babysitting)
• Professional (lawyers, doctors)
• Public (police, firefighters)
• Digital (streaming, apps)
        """)

    # ROUND 1
    if round_num == 1:
        choice = st.radio(
            "Round 1: What business do you start?",
            [
                "Open a haircut shop",
                "Sell sneakers",
                "Become a firefighter"
            ]
        )
        if st.button("Choose Round 1"):
            if choice == "Open a haircut shop":
                earned = random.randint(20, 40)
                st.success("Personal Service!")
                money += earned
            elif choice == "Become a firefighter":
                earned = random.randint(10, 25)
                st.success("Public Service!")
                money += earned
            else:
                st.error("That is a good, not a service.")
            st.session_state.svc_money = money
            st.session_state.svc_round = 2

    # ROUND 2
    elif round_num == 2:
        choice = st.radio(
            "Round 2: Students need help.",
            [
                "Sell notebooks",
                "Start tutoring",
                "Create gaming console"
            ]
        )
        if st.button("Choose Round 2"):
            if choice == "Start tutoring":
                earned = random.randint(30, 50)
                st.success("Professional Service!")
                money += earned
            else:
                st.error("That is a product.")
            st.session_state.svc_money = money
            st.session_state.svc_round = 3

    # ROUND 3
    elif round_num == 3:
        choice = st.radio(
            "Round 3: Online entertainment demand.",
            [
                "Start streaming app",
                "Sell DVDs",
                "Open toy factory"
            ]
        )
        if st.button("Choose Round 3"):
            if choice == "Start streaming app":
                earned = random.randint(40, 60)
                st.success("Digital Service!")
                money += earned
            else:
                st.error("That is a physical product.")
            st.session_state.svc_money = money
            st.session_state.svc_round = 4

    # RESULTS
    elif round_num == 4:

        st.subheader("📊 Business Summary")
        st.write(f"Total Money Earned: ${money}")

        if money >= 80:
            st.success("🏆 You understand services very well!")
            player["points"] += 30
            player["coins"] += 15

        elif money >= 40:
            st.info("👍 Good job learning services.")
            player["points"] += 20
            player["coins"] += 10

        else:
            st.warning("Keep learning goods vs services.")
            player["points"] += 10
            player["coins"] += 5

        st.subheader("🧠 Quick Reflection")

        correct = 0

        q1 = st.text_input("1. What is a service?")

        q2 = st.radio(
            "2. What are different types of services?",
            [
                "Personal, professional, public, digital",
                "Haircutting, tutoring, and house-cleaning",
                "Selling shoes, clothes, and ties"
            ]
        )

        q3 = st.text_input("3. What is the difference between a good and a service?")

        if st.button("Submit Answers"):

            if len(q1.strip()) > 5:
                correct += 1

            if q2 == "Personal, professional, public, digital":
                correct += 1

            if len(q3.strip()) > 5:
                correct += 1

            player["points"] += correct * 10
            player["coins"] += correct * 5

            st.success(f"You got {correct}/3 correct!")
            st.write(f"⭐ Points: {player['points']}")
            st.write(f"🪙 Coins: {player['coins']}")

        if st.button("Return to Menu"):
            st.session_state.svc_round = 1
            st.session_state.svc_money = 0
            st.session_state.page = "main"

# =========================
# PAGE ROUTER
# =========================

page = st.session_state.page

if page == "character":
    create_character_page()

elif page == "main":
    main_menu_page()

elif page == "earning":
    earning_money()

elif page == "saving":
    saving_money()

elif page == "credit_game":
    credit_card_game()

elif page == "investing":
    investing_page()

elif page == "services":
    service_city_game()