from repos.finance.payment_method_repo import PaymentMethodRepository

class PaymentMethodService:
    def __init__(self, db):
        self.db = db
        self.payment_method_repository = PaymentMethodRepository(self.db)

    def create_payment_method(self, user_id, method_name, method_type):
        return self.payment_method_repository.create_payment_method(user_id, method_name, method_type)

    def retrieve_all_payment_method(self):
        return self.payment_method_repository.retrieve_all_payment_method()
    
    def update_payment_method(self, payment_method_id, is_active):
        return self.payment_method_repository.update_payment_method(payment_method_id, is_active)
    
    def remove_payment_method(self, payment_method_id):
        return self.payment_method_repository.remove_payment_method(payment_method_id)