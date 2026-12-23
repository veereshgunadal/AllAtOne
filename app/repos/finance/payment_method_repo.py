from models.finance import PaymentMethodModel

class PaymentMethodRepository:
    def __init__(self, db):
        self.db = db

    def create_payment_method(self, user_id, method_name, method_type):
        payment_method = PaymentMethodModel(user_id=user_id, method_name=method_name, method_type=method_type)
        self.db.add(payment_method)
        self.db.commit()
        self.db.refresh(payment_method)
        return payment_method

    def retrieve_all_payment_method(self):
        payment_method = self.db.query(PaymentMethodModel).all()
        return payment_method

    def update_payment_method(self, payment_method_id, is_active):
        payment_method = self.db.query(PaymentMethodModel).filter(PaymentMethodModel.payment_method_id == payment_method_id).first()
        if payment_method is None:
            return None
        payment_method.is_active = is_active
        self.db.commit()
        self.db.refresh(payment_method)
    
    def remove_payment_method(self, payment_method_id):
        payment_method = self.db.query(PaymentMethodModel).filter(PaymentMethodModel.payment_method_id == payment_method_id).first()
        if payment_method is None:
            return None
        self.db.delete(payment_method)
        self.commit()