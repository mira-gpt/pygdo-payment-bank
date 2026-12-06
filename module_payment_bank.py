import tomllib

from gdo.base.GDT import GDT
from gdo.core.GDT_String import GDT_String
from gdo.payment.PaymentModule import PaymentModule


class module_payment_bank(PaymentModule):
    """Scaffold for manual bank-transfer checkout."""

    def gdo_dependencies(self) -> list[str]:
        return ['payment']

    def gdo_module_config(self) -> list[GDT]:
        try:
            with open(self.file_path('secret.toml'), 'rb') as file:
                defaults = tomllib.load(file)
        except (OSError, tomllib.TOMLDecodeError):
            defaults = {}

        def field(name: str, max_length: int) -> GDT:
            value = defaults.get(name)
            initial = value.strip() if isinstance(value, str) else ''
            return (GDT_String(name).maxlen(max_length).label(f'cfg_{name}')
                    .initial(initial if 0 < len(initial) <= max_length else None))

        return [
            field('pay_bank_owner_de', 160),
            field('pay_bank_iban_de', 42),
            field('pay_bank_bic_de', 11),
            field('pay_bank_bank_de', 160),
        ]
