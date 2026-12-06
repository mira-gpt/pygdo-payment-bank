from gdo.payment.PaymentModule import PaymentModule


class module_payment_bank(PaymentModule):
    """Scaffold for manual bank-transfer checkout."""

    def gdo_dependencies(self) -> list[str]:
        return ['payment']
