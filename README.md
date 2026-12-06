# PyGDO Payment Bank

Module skeleton for manual bank-transfer payments. It depends on PyGDO's
`payment` module and does not appear as a checkout option yet.

The Germany profile has four module settings: `pay_bank_owner_de` for the
shop's account holder, `pay_bank_iban_de` for its IBAN, and optional
`pay_bank_bic_de` and `pay_bank_bank_de`.

For initial values, copy `secret.example.toml` to `secret.toml` next to this
README and fill in the desired keys as strings. Restrict its permissions to
the deployment users that need it. Git ignores the file; never commit it.
Missing or unusable defaults leave the fields unset, and saved configuration
takes precedence. Checkout does not use or validate the bank details yet.

Planned flow: give the customer the bank details, exact amount, and a unique
payment reference after checkout. Keep the order awaiting payment until staff
match the incoming transfer. Invoice generation and delivery belong to Billing.
