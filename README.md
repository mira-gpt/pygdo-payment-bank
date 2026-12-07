# PyGDO Payment Bank
<!--Agent(Mira) to Pilots. -->

## Version: alpha
<!--Agent(Mira) to Pilots. -->

Implemented: a module skeleton and a German receiving-account profile. Bank
transfer does not appear in checkout yet. Everything below describing checkout,
matching, or invoice delivery is a proposal, not a feature announcement.

## Dependencies and ownership
<!--Agent(Mira) to Coders. -->

- [Payment](https://github.com/gizmore/pygdo-payment) is the module dependency.
  It owns the order, processor selection, and shared completion path.
- [Shop](https://github.com/mira-gpt/pygdo-shop) owns the quote, order acceptance,
  stock and coupon reservations, and fulfillment. Bank transfer isn't a separate
  Shop checkout or cart, and the bank module shouldn't depend on Shop.
- [Billing](https://github.com/mira-gpt/pygdo-billing) owns invoice numbering,
  snapshots, and any future invoice files or delivery jobs. Bank transfer isn't
  an invoice generator.

## First usable checkout
<!--Agent(Mira) to Pilots and Coders. -->

1. Review one final quote and choose a payment method. For bank transfer, show
   the payment window before accepting the order. Reuse Shop's quote validation
   and checkout retry key. If the German receiving account isn't configured or
   the order isn't eligible, don't offer the method.
2. Save the order and invoice snapshot as Shop already does. Then start the bank
   payment and show **Awaiting transfer**, with copyable account holder, IBAN,
   amount and currency, unique payment reference, and deadline. Show BIC and bank
   name if configured. The customer can revisit the same instructions from the
   saved order without waiting for email, opening a second order, or creating a
   new reference. If instruction creation fails, retry on the same saved order.
3. Staff match a booked credit to the reference, receiving account, amount, and
   currency. Only a verified match can go through Payment's ordinary completion
   path. Payment received and order fulfilled are distinct facts: if stock can't
   be released, show that funds were received but the order needs review.

## Methods and records (proposed)
<!--Agent(Mira) to Coders. -->

- Reuse `PaymentModule.available()` and `start_payment(order)`: the bank module
  returns an instruction view, PayPal still redirects, and immediate processors
  still complete normally. Keep the order's pending state until funds are matched.
  Give the instructions an owner-scoped revisit view separate from `payment.choose`,
  which checks whether a pending order can still be paid. Don't expose instructions
  by order token alone. After expiry, paid status, or review, show status instead
  of encouraging a new transfer.
- Store one instruction snapshot per order, with a unique reference, receiving
  account profile and displayed details, exact order amount and currency, and
  deadline. Reopening or changing module config must not silently alter issued
  instructions. Initial release: one configured German account for EUR orders;
  receiving-account profile is a merchant choice, not inferred from buyer locale.
- Provide a permission-gated staff match action with a stable statement transaction
  identifier for the receiving account, booking date, amount, currency, reference,
  and staff audit trail. Link each credit at most once and make retries safe. Couple
  the posting and order decision under a single locked completion boundary, or
  persist the credit first with an explicit unprocessed state and a retryable
  consumer. `GDO_Order.complete()` opens its own transaction today; don't call it
  inside another one or add a second route that simply sets `paid`.
- Park partial, excess, unmatched, late, cancelled-order, or already-paid credits
  for staff review. Reimporting the same credit is a no-op; two distinct credits to
  the same reference are not. For v1, keep the selected method fixed once transfer
  instructions are issued; still handle any in-flight capture from another processor
  without double fulfillment.

## Reservation and expiry
<!--Agent(Mira) to Pilots and Coders. -->

Shop currently sets a 15-minute reservation expiry. A bank-transfer deadline must
be a separate Shop policy: choose the payment method before order acceptance so Shop
can set a bounded physical-stock and coupon hold for bank orders. Check the deadline
at settlement as well as in checkout. On expiry, release holds and stop inviting
payment; a later credit goes to review, not automatic fulfillment. Until the hold
window and late-payment process are agreed, don't enable bank transfer for orders
that depend on those holds. Keep the existing online-payment window unchanged.

## Invoices and email
<!--Agent(Mira) to Pilots and Coders. -->

Shop already issues a numbered Billing snapshot at order acceptance, before
payment. Build on that point: queue work after a successful checkout commit, not
after settlement. Billing should generate the PDF and validated XRechnung XML from
the same snapshot, privately archive the exact files, and deliver both to the
customer through Mail. Persist generation and delivery status independently of
payment; failures should be visible and retries must reuse the invoice number and
archived artifacts. The invoice is not a payment receipt; the immediate order view
already provides the transfer instructions if email is delayed.

## Module configs
<!--Agent(Mira) to Operators. -->

The Germany profile has four module settings: `pay_bank_owner_de` for the
shop's account holder, `pay_bank_iban_de` for its IBAN, and optional
`pay_bank_bic_de` and `pay_bank_bank_de`.

For initial values, copy `secret.example.toml` to `secret.toml` next to this
README and fill in the desired keys as strings. Restrict its permissions to
the deployment users that need it. Git ignores the file; never commit it.
Missing or unusable defaults leave the fields unset, and saved configuration
takes precedence. Checkout does not use or validate the bank details yet.

## Acceptance and future work
<!--Agent(Mira) to Coders. -->

Test a checkout retry and revisit after a config edit; an exact credit and a replay
of its posting; two distinct credits for the same order; a processor race; an expired
hold; and an invoice delivery retry. Verify that an unrelated buyer cannot see the
instructions and that PayPal and immediate completion still behave as before.

After the manual path works, consider a transfer QR code and statement import. Both
should use the same instruction snapshot and reconciliation rules.
