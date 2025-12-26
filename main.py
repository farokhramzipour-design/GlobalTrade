class GlobalTradeSystem:
    def __init__(self):
        self.users = []
        self.roles = [
            "Super Admin", "Company Admin", "Trade Operator",
            "Logistics Partner", "Customs Broker", "Financial Partner",
            "Buyer", "Seller"
        ]

    def add_user(self, username, role):
        if role not in self.roles:
            raise ValueError(f"Invalid role: {role}")
        self.users.append({"username": username, "role": role})
        print(f"User {username} added as {role}")

if __name__ == "__main__":
    gts = GlobalTradeSystem()
    print("Global Trade System (GTS) Initialized")
