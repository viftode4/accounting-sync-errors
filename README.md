# Accounting sync errors: what each one means and what to check first

Search [168 troubleshooting guides](https://challenge.iftodo.ai/error-search.html) by error message, code or connector. Each entry below points to a first check and the full guide.

## Can two paid invoices have the wrong payments?

[Try the Xero payment example](https://challenge.iftodo.ai/xero-links.html). Both invoices show zero due. The payment references reveal the swap. Compare known links or choose **Several possible invoices** to see why three payments and two invoices can leave one payment unmatched without revealing which one. The second check assumes one whole invoice per payment and one payment per invoice. For offline use, [download xero-links.html](https://github.com/viftode4/accounting-sync-errors/releases/download/v1.2.1/xero-links.html). Rebuild it with `python3 xero-example.py` after building the worksheet.

## Why did a card payment of 90.00 produce an invoice deposit of 87.00?

The 3.00 gap could match a processing fee. Compare the card payment with the deposit field on that invoice before using the bank payout to explain it. [Try the 6460 comparison](https://challenge.iftodo.ai/quickbooks-6460-invoice-deposit-mismatch.html) with your own figures. The calculation runs in your browser.

## Check a column of errors offline

[Open the worksheet](https://challenge.iftodo.ai/sync-errors.html) and choose **Download for offline use** to save the HTML file. Choose QuickBooks, Xero or Webgility and try the example. For your own batch, paste just the error column, one message per line. Leave out personal details and credentials.

Repeated messages share a first check and line numbers. One line can point to several checks. The worksheet uses 75 labels and excerpts from this index. Some need context, including QuickBooks 6000. A match suggests where to investigate. It cannot verify your books or tell you to retry a batch.

The file works offline. Opening a guide visits a fixed IfToDo link without any pasted text. To build the file locally, run `python3 build.py` in this directory.

## Does a payout match the bank?

Use the [Shopify payout comparison](https://challenge.iftodo.ai/shopify-payout.html) or the [Stripe payout comparison](https://challenge.iftodo.ai/stripe-payout.html) for one payout. Compare the transaction export, the QuickBooks deposit lines and the bank credit. Both tools run in your browser.

Use these links for the comparison. In our tests, older tools linked inside some guides reported matches when the currency labels disagreed. Even when totals agree, check which accounts received the entries.

## Which supplier order got the credit?

[Compare four Shopify and Printify examples](examples/split-credits/). The wallet closes at $24 every time. Two examples even have identical totals per supplier order, yet different credits went to each.

## Find a guide

If a sales record is missing, duplicated or different in two systems, start with the record in question. If you can’t find a matching guide, [see a sample diagnosis and the €49 review for one sale](https://iftodo.ai/sales-sync-diagnosis?utm_source=github&utm_medium=directory&utm_campaign=one_sale). For login and setup errors, use the free guides below.

[Download the guide index as CSV](https://raw.githubusercontent.com/viftode4/accounting-sync-errors/master/guides.csv) or [browse it on GitHub](guides.csv). Filter `one_record_review_eur` for 49 to see the 89 guides offering that review. A blank means the guide has no checkout link for this service. The optional `message_or_excerpt` field includes short labels and partial messages. Check the connector and full error before choosing a guide.

The first 156 links were checked on 13 December 2026 and the eleven additions on 15 December. Made by SLIME.


## QuickBooks Online payment, inventory and reporting errors (10)

- **[QuickBooks Online error 10100 "Result Set Big Error"](https://challenge.iftodo.ai/quickbooks-10100-result-set-big.html)**. Narrow the report before treating an empty export as missing sales.
- **[QuickBooks Online 6000 · Un numéro de compte existe déjà dans QuickBooks en ligne](https://challenge.iftodo.ai/quickbooks-6000-account-number-fr.html)**. Repérez le compte associé au numéro signalé avant de relancer la synchronisation.
- **[QuickBooks Online 6000 · QuickBooks rejected an update to a deleted list entry](https://challenge.iftodo.ai/quickbooks-6000-deleted-list-element.html)**. Check the saved identifier and status of the list entry before sending another update.
- **[QuickBooks Online 6000 · QuickBooks needs a cost of goods sold account for an inventory item](https://challenge.iftodo.ai/quickbooks-6000-inventory-cost-account.html)**. Check the inventory item’s expense account reference before replaying the sync.
- **[QuickBooks Online error 6070 "Amount calculation incorrect in the request"](https://challenge.iftodo.ai/quickbooks-6070-amount-calculation.html)**. Compare the submitted amount with the unit price and quantity on one rejected line.
- **[QuickBooks Online error 6450 "Attempt to Void Transaction failed"](https://challenge.iftodo.ai/quickbooks-6450-settled-void.html)**. Check whether the payment already settled and whether a refund was recorded before retrying a failed void.
- **[QuickBooks Online error 6460 "Invoice MAS Transaction Deposit Amount mismatch"](https://challenge.iftodo.ai/quickbooks-6460-invoice-deposit-mismatch.html)**. Compare the deposit on one invoice with the card amount for the same payment before changing the invoice.
- **[QuickBooks Online error 6480 "Matched Tranasction Delete Error"](https://challenge.iftodo.ai/quickbooks-6480-matched-transaction-delete.html)**. Trace both sides of a QuickBooks bank match before treating a second entry as a duplicate.
- **[QuickBooks Online error 6520 "Missing Inventory Item Quantity"](https://challenge.iftodo.ai/quickbooks-6520-missing-inventory-quantity.html)**. Find which tracked product lost its quantity between the order and the invoice.
- **[QuickBooks Online error 6540 "Deposited Transaction cannot be changed"](https://challenge.iftodo.ai/quickbooks-6540-payment-in-deposit.html)**. Find the deposit containing a payment and check the other receipts before retrying a QuickBooks update.

## QuickBooks Online (API and connection errors) (35)

- **[QuickBooks Online error 2030 "Invalid ID"](https://iftodo.ai/fix/quickbooks-2030-invalid-id)**. Check the numeric ID sent on a rejected QuickBooks payment before changing its invoice or customer link.
- **[QuickBooks Online error 6270 "Transaction date is prior to start date for inventory item"](https://iftodo.ai/fix/quickbooks-6270-inventory-start-date)**. Find which inventory item starts after the invoice date when QuickBooks rejects an older sale during a backfill.
- **[QuickBooks Online error 6440 "Transaction Detail Information Required"](https://iftodo.ai/fix/quickbooks-6440-transaction-detail-required)**. Trace the sales line missing a product or service when QuickBooks rejects a connector invoice with code 6440.
- **[QuickBooks Bill Payment import “TxnID Cannot Be Linked”](https://iftodo.ai/fix/quickbooks-business-importer-txnid-cannot-be-linked)**: Check the bill reference and vendor on one rejected Business Importer Bill Payment before uploading it again.
- **[QuickBooks Business Importer “Cannot construct instance of BillableSt”](https://iftodo.ai/fix/quickbooks-business-importer-invalid-billable-status)**: Check the exact Billable status value mapped from a rejected bill or purchase row in Business Importer.
- **[QuickBooks OAuth “The redirect_uri query parameter value is invalid”](https://iftodo.ai/fix/quickbooks-oauth-redirect-uri-query-parameter-invalid)**: The Intuit consent screen rejects the callback URL. Compare the redirect_uri the browser sends with the URI saved for that app.
- **[QuickBooks OAuth “invalid_client” when exchanging an authorization code](https://iftodo.ai/fix/quickbooks-oauth-invalid-client-token-exchange)**: Intuit returns invalid_client at the token endpoint after the QuickBooks consent screen. Check the client credentials and the Basic authorization header.
- **[QuickBooks Online error 10000 "An application error has occurred while processing your request"](https://iftodo.ai/fix/quickbooks-10000-system-failure-error)**: Use the SystemFailureError detail and intuit_tid response header to trace a QuickBooks Online error 10000. [Check whether one sale is missing before retrying](https://challenge.iftodo.ai/error-search.html#quickbooks-10000-system-failure-error).
- **[QuickBooks Online error 2010 "Request has invalid or unsupported property"](https://iftodo.ai/fix/quickbooks-2010-invalid-or-unsupported-property)**: Check the property named in the 2010 fault and inspect the JSON actually sent by the connector. [Check whether one sale is missing before retrying](https://challenge.iftodo.ai/error-search.html#quickbooks-2010-invalid-or-unsupported-property).
- **[QuickBooks Online error 2020 "Required param missing"](https://iftodo.ai/fix/quickbooks-2020-required-param-missing)**: Find the required field QuickBooks Online names in a 2020 fault, such as Line.DetailType on an estimate.
- **[QuickBooks Online error 2060 "Invalid Date Format"](https://iftodo.ai/fix/quickbooks-2060-invalid-date-format)**: Check how the connector wrote the date of one rejected sale, especially if it came from a spreadsheet.
- **[QuickBooks Online error 2070 "Invalid Date"](https://iftodo.ai/fix/quickbooks-2070-invalid-date)**: Check the calendar day on the rejected invoice and how the connector calculated it.
- **[QuickBooks Online error 2080 "Invalid Number Format"](https://iftodo.ai/fix/quickbooks-2080-invalid-number-format)**: Trace how an invoice quantity or other numeric field moved from the export into the request.
- **[QuickBooks Online error 2090 "Invalid Number"](https://iftodo.ai/fix/quickbooks-2090-invalid-number)**: Check whether the number sent for a sale is allowed in the destination field.
- **[QuickBooks Online error 2100 "Invalid Decimal Format"](https://iftodo.ai/fix/quickbooks-2100-invalid-decimal-format)**: Check the decimal separator and grouping characters in the value sent for a rejected invoice line.
- **[QuickBooks Online error 2110 "Invalid Decimal"](https://iftodo.ai/fix/quickbooks-2110-invalid-decimal)**: Compare the original unit rate, calculated line total and value the connector sent to QuickBooks.
- **[QuickBooks Online error 2290 "NegativeAmount"](https://iftodo.ai/fix/quickbooks-2290-negative-amount)**: Check the sign on a rejected journal line and the posting direction sent with it.
- **[QuickBooks Online error 2500 "Invalid Reference Id" when syncing sales](https://iftodo.ai/fix/quickbooks-2500-invalid-reference-id)**: Your sync fails with Invalid Reference Id : Line.SalesItemLineDetail.ItemRef (code 2500), or the same message for CustomerRef, AccountRef or TaxCodeRef.
- **[QuickBooks Online error 3100 "AuthorizationFailed" (003100, HTTP 403)](https://iftodo.ai/fix/quickbooks-3100-authorization-failed)**: Check the Accounting OAuth scope and the API host when QuickBooks Online returns AuthorizationFailed with code 003100.
- **[QuickBooks Online error 3200 "ApplicationAuthenticationFailed"](https://iftodo.ai/fix/quickbooks-3200-application-authentication-failed)**: Check the access token on a QuickBooks Online Accounting API request that returns ApplicationAuthenticationFailed and HTTP 401.
- **[QuickBooks Online error 4000 "Error parsing query"](https://iftodo.ai/fix/quickbooks-4000-error-parsing-query)**: Use QueryParserError to locate the syntax QuickBooks rejected, including a customer name with an apostrophe.
- **[QuickBooks Online error 4001 "QueryValidationError" on a Purchase EntityRef filter](https://iftodo.ai/fix/quickbooks-4001-invalid-query-entityref-not-queryable)**: QuickBooks Online rejects a Purchase query with QueryValidationError when the WHERE clause filters on EntityRef.
- **[QuickBooks Online error 5010 "Stale Object Error" when an app updates an invoice](https://iftodo.ai/fix/quickbooks-5010-stale-object-error)**: An update to an invoice, payment or customer fails with Stale Object Error (code 5010). It's often intermittent, and the record in QuickBooks looks fine.
- **[QuickBooks Online error 5020 "Permission Denied Error" on Account read](https://iftodo.ai/fix/quickbooks-5020-permission-denied)**: Check the QuickBooks company plan and user access when the 5020 fault says Missing permission on Account to Read.
- **[QuickBooks Online error 6000 on Amount Received and selected charges](https://iftodo.ai/fix/quickbooks-6000-amount-received)**: Check how much of each invoice the connector selected for this payment and which credits it used.
- **[QuickBooks Online error 6000 “Amount must be zero for bundle line items”](https://iftodo.ai/fix/quickbooks-6000-bundle-line)**: Compare the bundle header with the individual items on one rejected invoice before changing the sale total.
- **[QuickBooks Online error 6000 when a Debtors line needs a customer](https://iftodo.ai/fix/quickbooks-6000-debtors-customer)**: Check the customer assigned to the Debtors line of a rejected QuickBooks journal entry.
- **[QuickBooks Online error 6000 "A business validation error has occurred" on taxes](https://iftodo.ai/fix/quickbooks-6000-business-validation-error-tax)**: Your connector fails with code 6000 "A business validation error has occurred while processing your request", and the detail mentions tax, a tax rate.
- **[QuickBooks Online error 610 "Object Not Found"](https://iftodo.ai/fix/quickbooks-610-object-not-found)**: Trace a QuickBooks Online error 610 to the record ID requested or to an inactive reference on the transaction.
- **[QuickBooks Online error 6100 "Invalid Line TaxCode in the request"](https://iftodo.ai/fix/quickbooks-6100-invalid-line-taxcode)**: Check the sales item line tax mapping when a US QuickBooks Online invoice fails with code 6100.
- **[QuickBooks Online error 6140 "Duplicate Document Number Error" from your sync app](https://iftodo.ai/fix/quickbooks-6140-duplicate-document-number)**: Your connector (Shopify, Zapier, A2X, Synder, n8n) fails with Duplicate Document Number Error : You must specify a different number. This number has.
- **[QuickBooks Online error 6240 "Duplicate Name Exists Error"](https://iftodo.ai/fix/quickbooks-6240-duplicate-name-exists)**: Find the existing QuickBooks contact behind error 6240 and match the sync to the correct customer.
- **[QuickBooks Payments ACH Return R03 “No Account”](https://iftodo.ai/fix/quickbooks-payments-r03-no-account)**: For QuickBooks Payments return code R03, use Intuit’s rejection email to see whether to check the customer’s bank details or your merchant account.
- **[QuickBooks Square deposits not matching (cause check)](https://iftodo.ai/fix/quickbooks-square-deposits-not-matching)**: A Square deposit is a net payout, not a day's sales. Check fees, refunds and adjustments, the transfer cutoff, instant transfers, a deposit added twice, and a payout still waiting in the Square app.
- **[QuickBooks connection keeps dropping: "invalid_grant" / refresh token failed](https://iftodo.ai/fix/quickbooks-invalid-grant-connection-keeps-disconnecting)**: Your app or automation suddenly stops posting to QuickBooks Online, with {"error":"invalid_grant"}, "Refresh OAuth 2 Access token with Refresh Token.

## Webgility (26)

- **[Webgility Shopify “Please verify that the transaction is already existing in QuickBooks or not”](https://iftodo.ai/fix/shopify-webgility-payout-transaction-already-existing)**. QuickBooks shows the order but Webgility cannot post the payout. Check the order link and existing payments before retrying.
- **[Webgility Shopify payout “Re-download the orders”](https://iftodo.ai/fix/shopify-webgility-redownload-orders)**. Find the incompletely downloaded Shopify order or unmapped item blocking a Webgility Desktop payout, and verify any existing QuickBooks posting before retrying.
- **[Webgility Shopify “Invalid reference to the payment method ‘unknown’”](https://iftodo.ai/fix/shopify-webgility-unknown-payment-method)**. Find the method Shopify recorded, check how Webgility sends it, and verify its QuickBooks Desktop mapping before retrying the payout.
- **[Webgility Shopify payout “Please verify data and settings”](https://iftodo.ai/fix/shopify-webgility-verify-data-and-settings)**. For this Webgility Desktop payout error, check the Overpayment Item in the connected QuickBooks file before trying the payout again.
- **[Webgility Amazon settlement “QBTxnID Not Found in QuickBooks”](https://iftodo.ai/fix/webgility-amazon-qbtxnid-not-found)**. Trace the Amazon order called out at Post Payments to its original QuickBooks Desktop record and see which settlement steps already posted.
- **[Webgility QuickBooks “You cannot set the quantity for items of this type”](https://iftodo.ai/fix/webgility-marketplace-tax-quantity)**. Check the QuickBooks item type mapped to marketplace tax when Webgility Desktop rejects an order with an item quantity error.
- **[Webgility payout item “not found in quickbook”](https://iftodo.ai/fix/webgility-payout-item-not-found-in-quickbook)**. Use the SKU and order on Webgility Desktop’s stopped payout to map the intended QuickBooks item and continue posting.
- **[QuickBooks Desktop “You cannot use the same tax item in both the line items and the transaction tax”](https://iftodo.ai/fix/quickbooks-webgility-same-tax-item-line-and-transaction)**: Check the product mapping and non-taxable sales tax item for a Webgility Desktop order rejected by QuickBooks.
- **[QuickBooks Online “The Discount Amount Can't be Greater than the Subtotal”](https://iftodo.ai/fix/quickbooks-webgility-discount-greater-than-subtotal)**: Compare the order subtotal and discount in Webgility Online and the sales channel before attempting another QuickBooks post.
- **[QuickBooks Online “You can only use one foreign currency per transaction”](https://iftodo.ai/fix/quickbooks-webgility-one-foreign-currency-per-transaction)**: Trace the currency of an Amazon order through Webgility Online and the QuickBooks Online records assigned to it.
- **[QuickBooks “Please Choose an Account of Type Bank or Other Current Assets”](https://iftodo.ai/fix/webgility-quickbooks-choose-bank-or-other-current-assets)**: Check the Webgility transaction mapping against the QuickBooks Online account type.
- **[QuickBooks “Sales Tax Detail Line Must Have a Vendor”](https://iftodo.ai/fix/webgility-quickbooks-sales-tax-detail-line-must-have-a-vendor)**: Inspect the account mapped to an Amazon settlement expense check in Webgility Desktop.
- **[Webgility Amazon settlement “Order no. is in ignored status”](https://iftodo.ai/fix/webgility-amazon-settlement-order-ignored)**: Find the ignored order blocking Amazon settlement posting to QuickBooks Desktop.
- **[Webgility QuickBooks error 2390 “There is no income account associated with the item”](https://iftodo.ai/fix/webgility-quickbooks-2390-no-income-account)**: Check the income account used when Webgility Online creates the item named in QuickBooks Online error 2390.
- **[Webgility QuickBooks “This transaction has been deposited”](https://iftodo.ai/fix/webgility-quickbooks-this-transaction-has-been-deposited)**: Find which QuickBooks Online bank deposit contains the Webgility payment or sales receipt before trying to un-sync the order.
- **[Webgility Shopify "Error while creating new item. The accounting period has closed"](https://iftodo.ai/fix/shopify-webgility-accounting-period-has-closed)**: Check the inventory start date Webgility Online sends to QuickBooks when posting a Shopify order that needs a new inventory item.
- **[Webgility Shopify payout “Index was out of range”](https://iftodo.ai/fix/shopify-webgility-payout-index-out-of-range)**: Check the credit memo for a Shopify refund before rerunning payout posting to QuickBooks Desktop.
- **[Webgility Shopify payout “Invoice was not paid yet”](https://iftodo.ai/fix/shopify-webgility-invoice-was-not-paid-yet)**: Check which Shopify order payment is missing from QuickBooks Desktop before reposting the payout.
- **[Webgility Shopify refund “invalid amount format”](https://iftodo.ai/fix/shopify-webgility-refund-invalid-amount-format)**: Check Marketplace Tax posting when a Shopify payout stops on the refund step in Webgility Desktop.
- **[Webgility Shopify “Payout is Partially Posted to QuickBooks”](https://iftodo.ai/fix/shopify-webgility-payout-partially-posted)**: Check which entries from a Shopify payout reached QuickBooks Desktop before using Undo Partially Posted in Webgility.
- **[Webgility Shopify “You can't use negative rates on inventory items”](https://iftodo.ai/fix/shopify-webgility-negative-rates-on-inventory-items)**: Check which QuickBooks Desktop item receives the Shopify discount when a discounted order fails to post.
- **[Webgility Shopify “You cannot apply payment more than the settled amount”](https://iftodo.ai/fix/shopify-webgility-payment-more-than-settled-amount)**: Compare the payment for one Shopify order in the payout detail with its QuickBooks Desktop invoice.
- **[Webgility Square “Synchronize Sales Channel” 404 Not Found](https://iftodo.ai/fix/square-webgility-synchronize-sales-channel-404)**: Test the Square connection in Webgility Online before attempting to replay order posting.
- **[Webgility to QuickBooks “Order(s) Not Yet Recorded as Sales”](https://iftodo.ai/fix/webgility-order-not-yet-recorded-as-sales)**: Check whether the original order reached QuickBooks Online before reposting its refund in Webgility Online.
- **[Webgility “Date or amount does not match with the payment transaction attached with Invoice but the GUID matched”](https://iftodo.ai/fix/webgility-amazon-payment-date-amount-guid-matched)**: Compare the Amazon settlement line with the order and the attached payment in QuickBooks Desktop.
- **[Webgility “The debit and credit are not balanced”](https://iftodo.ai/fix/webgility-quickbooks-debit-credit-not-balanced)**: Find the uncategorized settlement line before posting a QuickBooks Online journal entry.

## Xero (29)

- **[Xero invoice update blocked by an applied payment or credit note](https://challenge.iftodo.ai/xero-invoice-payment-allocated.html)**. A 120.00 invoice could have a 90.00 receipt and 30.00 in credits. Check both before recording another payment.

- **[Xero invoice error “The line total … does not match the expected line total …”](https://iftodo.ai/fix/xero-invoice-line-total-mismatch)**. Xero calculated a different amount for one invoice line. Compare the quantity, unit price, discount and rounding before changing the total.
- **[Xero "Due Date cannot be empty"](https://iftodo.ai/fix/xero-invoice-missing-due-date)**. Find where the payment terms for a rejected Xero invoice stopped turning into a due date.
- **[Xero "Invoice not of valid type for creation"](https://iftodo.ai/fix/xero-invoice-type-for-creation)**. Check whether the connector sent a customer credit through the Xero invoice operation.
- **[Xero "Invoice Type must be specified"](https://iftodo.ai/fix/xero-invoice-type-required)**. A sale can have a type in the connector preview and still reach Xero without an invoice type. Check the actual invoice sent.
- **[Xero payment error when the account code or Account ID is missing](https://iftodo.ai/fix/xero-payment-account-required)**. Xero cannot identify the account on a payment. Check where the connector placed the account reference before posting another payment.

- **[Xero "Cannot create Xero payment: invalid invoice status (VOIDED)"](https://iftodo.ai/fix/xero-ignition-invalid-invoice-status-voided)**. Trace the invoice linked to an Ignition payment before recreating a voided Xero invoice or retrying reconciliation.
- **[Xero "Invoice # must be unique."](https://iftodo.ai/fix/xero-invoice-number-must-be-unique)**. Xero rejected a duplicate invoice number. Compare the source sale and Xero invoice before changing the number or sending it again.
- **[Xero "The Total for this document must be greater than or equal to zero"](https://iftodo.ai/fix/xero-invoice-total-below-zero)**. Find the line that makes a Xero sales invoice negative. Separate a duplicated discount from a credit owed to the customer.
- **[Xero "Payment amount exceeds the amount outstanding on this document"](https://iftodo.ai/fix/xero-payment-exceeds-amount-outstanding)**. Compare a rejected Xero payment with the open sales invoice balance and identify a previous payment, credit or incorrect invoice link.
- **[Xero "Invoice not of valid status for modification"](https://iftodo.ai/fix/xero-invoice-not-of-valid-status-for-modification)**: Xero rejects an invoice update with Invoice not of valid status for modification. Check the status in Xero and the fields in the update.
- **[Xero "No property or field 'ACCPAY' exists in type 'Invoice'"](https://iftodo.ai/fix/xero-queryparseexception-no-property-or-field-accpay)**: Xero returns QueryParseException with No property or field 'ACCPAY' exists in type 'Invoice' when a bills query leaves the type value unquoted.
- **[Xero 401 "Unauthorized" after the access token expires](https://iftodo.ai/fix/xero-401-unauthorized-expired-access-token)**: A Xero request returns HTTP 401 Unauthorized after the access token’s expiry. Check which token the app puts in the request.
- **[Xero 403 "AuthenticationUnsuccessful": app connected but nothing posts](https://iftodo.ai/fix/xero-403-authenticationunsuccessful)**: Your integration shows connected, but every request to Xero returns 403 AuthenticationUnsuccessful or "You are not permitted to access this resource".
- **[Xero API 500 "Internal Error" when a sync writes a record](https://iftodo.ai/fix/xero-500-internal-error)**: Xero returns HTTP 500 Internal Error. If this was a write, check whether Xero saved the record before sending it again.
- **[Xero Bank Feeds “Duplicate Statement Received” (409)](https://iftodo.ai/fix/xero-bank-feeds-duplicate-statement-received)**: Xero can return HTTP 202 for a statement batch with an individual statement marked REJECTED and “Duplicate Statement Received”. Check the result for that statement before sending it again.
- **[Xero CSV import “The file you uploaded does not contain valid statement data”](https://iftodo.ai/fix/xero-csv-no-valid-statement-data)**: Check dates, blank rows and field mapping when Xero rejects a manually uploaded bank statement.
- **[Xero Feed Connections 2.0 “bank-feed-not-found” (404)](https://iftodo.ai/fix/xero-bank-feeds-bank-feed-not-found)**: Xero returns bank-feed-not-found when the requested feed is missing, belongs to another app, or the identifier is not a valid GUID.
- **[Xero OAuth "invalid_grant" when refreshing an access token](https://iftodo.ai/fix/xero-invalid-grant-refresh-token)**: The Xero token endpoint returns invalid_grant during refresh. Check which refresh token the next run loads.
- **[Xero PHP "Invoice::setDueDate() must implement interface DateTimeInterface, string given"](https://iftodo.ai/fix/xero-php-setduedate-datetimeinterface-string-given)**: The calcinai Xero PHP wrapper raises Invoice::setDueDate() must implement interface DateTimeInterface, string given when it gets a due date as text.
- **[Xero Payroll NZ “403 Forbidden” on GET Employees](https://iftodo.ai/fix/xero-payroll-nz-employees-403-forbidden)**: The Xero Payroll NZ Employees endpoint returns 403 Forbidden. Check the tenant ID against the app’s current connections.
- **[Xero Tap to Pay “No Stripe account linked to invoice”](https://iftodo.ai/fix/xero-tap-to-pay-no-stripe-account-linked-to-invoice)**: Check the Stripe connection and the payment service assigned to one Xero invoice before retrying Tap to Pay.
- **[Xero invoices "NoDataProcessedException" (ErrorNumber 17)](https://iftodo.ai/fix/xero-invoice-nodataprocessedexception)**: Xero returns NoDataProcessedException and No data has been processed for this endpoint when the invoice request body is unusable. [Check whether one sale is missing before retrying](https://challenge.iftodo.ai/error-search.html#xero-invoice-nodataprocessedexception).
- **[Xero sync stops halfway: rate limit (HTTP 429, "Minute Limit")](https://iftodo.ai/fix/xero-rate-limit-minute-limit-sync-stops)**: A bulk sync, backfill or month-end import to Xero stops partway with HTTP 429, "rate limit exceeded" or "Minute Limit", and some records are in Xero.
- **[Xero webhook "Response contained a body" during validation](https://iftodo.ai/fix/xero-webhook-response-contained-a-body)**: Xero’s webhook check reports Response contained a body during the intent-to-receive test. Inspect the bytes your webhook endpoint returns.
- **[Xero “Organisation is not subscribed to currency” on an invoice](https://iftodo.ai/fix/xero-organisation-is-not-subscribed-to-currency)**: Xero rejects the invoice with “Organisation is not subscribed to currency” and a currency code. Check the invoice currency against the currencies enabled in that organisation.
- **[Xero “unauthorized_client : Invalid scope for client” at consent](https://iftodo.ai/fix/xero-oauth-unauthorized-client-invalid-scope)**: Xero stops at consent with “Invalid scope for client”. Check which scope was added to the authorization link.
- **[Xero: "Account code '820' is not a valid code for this document"](https://iftodo.ai/fix/xero-account-code-is-not-a-valid-code-for-this-document)**: Your sync or import to Xero fails with Account code 'NNN' is not a valid code for this document, even though the account exists in your chart of accounts.
- **[Xero: "The TaxType code does not exist or cannot be used for this type of transaction"](https://iftodo.ai/fix/xero-taxtype-code-does-not-exist-or-cannot-be-used)**: Invoices or bills fail with The TaxType code 'X' does not exist or cannot be used for this type of transaction, or cannot be used with account code '200'.

## AutoEntry (11)

- **[AutoEntry Xero “You have reached the limit of invoices you can approve”](https://iftodo.ai/fix/autoentry-xero-limit-of-invoices-you-can-approve)**: Check the connected Xero organisation’s invoice allowance before reattempting invoices that AutoEntry could not publish.
- **[AutoEntry to Xero “attachment could not be uploaded”](https://iftodo.ai/fix/autoentry-xero-attachment-could-not-be-uploaded)**: Check whether the transaction already exists in Xero before trying to send its missing AutoEntry attachment.
- **[AutoEntry “Invalid or missing Cost Code”](https://iftodo.ai/fix/autoentry-invalid-or-missing-cost-code)**: Check whether the selected cost code is allowed for the supplier or customer on a failed invoice.
- **[AutoEntry “Invoice Date is greater than today's date”](https://iftodo.ai/fix/autoentry-invoice-date-greater-than-today)**: Verify the source invoice date and how AutoEntry interpreted its date format.
- **[AutoEntry “Invoice date cannot be after due date”](https://iftodo.ai/fix/autoentry-invoice-date-cannot-be-after-due-date)**: Compare the invoice date and due date AutoEntry extracted before republishing a failed invoice.
- **[AutoEntry “Invoice/Bill Already Exists in your Accounts Package”](https://iftodo.ai/fix/autoentry-invoice-bill-already-exists)**: Check AutoEntry's four duplicate criteria and see whether the existing bill needs its image attached.
- **[AutoEntry “Line Item Net does not match Invoice Net”](https://iftodo.ai/fix/autoentry-line-item-net-does-not-match-invoice-net)**: Find which AutoEntry line changed when the line-item sum no longer agrees with the invoice summary.
- **[AutoEntry “String too long” when publishing an invoice](https://iftodo.ai/fix/autoentry-invoice-string-too-long)**: Check the invoice number or reference length against the limit in AutoEntry's publishing guidance.
- **[AutoEntry “This invoice won't be posted to accounting software as there is no Net amount”](https://iftodo.ai/fix/autoentry-invoice-no-net-amount)**: Distinguish a missing net value from a tax-only invoice AutoEntry cannot publish.
- **[AutoEntry “Unable to pay invoice”](https://iftodo.ai/fix/autoentry-unable-to-pay-invoice)**: Compare the payment method on a paid purchase invoice with the supplier settings before publishing.
- **[QuickBooks “Only one a/r or a/p account allowed per transaction”](https://iftodo.ai/fix/autoentry-quickbooks-only-one-ar-ap-account)**: Check the accounts assigned to a bill and its lines when AutoEntry cannot publish it.

## QuickBooks Web Connector (8)

- **[QBWC1048 "QuickBooks Web Connector could not verify the web application server certificate."](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1048-server-certificate)**: Web Connector rejects a .qwc file during the server certificate check. Find the Certificate URL and underlying exception in QWCLog.txt.
- **[QuickBooks Web Connector QBWC1012 "Authentication failed due to the following error message"](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1012-authentication-failed)**: Use the exception following QBWC1012 and the app server log to trace an authenticate() failure.
- **[QuickBooks Web Connector QBWC1013 "Could not start QuickBooks."](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1013-could-not-start-quickbooks)**: Web Connector runs with the company file open but fails with QBWC1013 when QuickBooks is closed. Check the returned file path and automatic login.
- **[QuickBooks Web Connector QBWC1039 "Unique OwnerID/FileID pair value required"](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1039-unique-ownerid-fileid-pair)**: Clear an existing app stamp with Intuit’s CP3 tool when the QBWC1039 message names the OwnerID/FileID pair.
- **[QuickBooks Web Connector QBWC1040 "Web Connector did not provide a valid username and/or password"](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1040-invalid-username-password)**: Set the app-issued password in Web Connector and replace its QWC file if the app still cannot connect.
- **[QuickBooks Web Connector QBWC1042 "ReceiveResponseXML failed" with HTTP 413](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1042-http-413)**: QuickBooks produced the report, but the Web Connector received HTTP 413 when posting it to the application. Check the receiving endpoint and report size.
- **[QuickBooks Web Connector QBWC1053 "A modal dialog box is showing in the QuickBooks user interface"](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1053-modal-dialog-box)**: Open the company file and close any QuickBooks dialog that blocks the Web Connector update.
- **[QuickBooks Web Connector QBWC1085 "QuickBooks was unable to write to the log file"](https://iftodo.ai/fix/quickbooks-web-connector-qbwc1085-unable-to-write-log-file)**: Keep Web Connector working by renaming QWCLOG.TXT. For a company with no connected app, remove the Windows startup shortcut.

## Shopify and QuickBooks (9)

[Compare one Shopify payout with QuickBooks and the bank](https://challenge.iftodo.ai/shopify-payout.html). Check the payout currency before comparing amounts.

- **[Why are Shopify net sales different from the net payout?](https://iftodo.ai/fix/shopify-net-sales-vs-net-payout)**. A store can show $850 in net sales and receive $920 in the bank. Follow gross sales, discounts, reversals, tax, shipping and processing fees through one Shopify payout.

- **[Shopify not syncing with QuickBooks Online (cause check)](https://iftodo.ai/fix/shopify-not-syncing-with-quickbooks)**: "Not syncing" means something different for each Shopify–QuickBooks connector. Find yours, then check the four places orders get stuck: review queues, payment status, rejected records and design choices.
- **[Shopify customer charged but no order created](https://challenge.iftodo.ai/shopify-paid-no-order.html)**. Check the payment provider and Shopify Timeline for the same attempt. Prepare a support note without entering customer details.
- **[Shopify order missing from the payout report at month-end close? Check the gateway first](https://iftodo.ai/fix/shopify-order-missing-from-payout-other-gateway)**: A paid Shopify order that appears in no Shopify Payments payout may have been settled by another gateway, or may have no order record at all. Trace it before you close the month.
- **[Shopify orders duplicated in QuickBooks Online (cause check)](https://iftodo.ai/fix/shopify-quickbooks-duplicate-invoices)**: Trace one Shopify order in QuickBooks Online to find whether two connectors, a payment update, a reimport, a manual entry or the bank feed created a duplicate.
- **[Shopify payout doesn't match the bank deposit in QuickBooks?](https://iftodo.ai/fix/shopify-payouts-quickbooks-not-reconciling)**: Trace one Shopify Payments payout from its transaction detail to QuickBooks and the bank. Check fees, refunds, chargebacks, timing, gateways, and adjustments.
- **[Shopify payout in transit at month end (what to book and what to check)](https://iftodo.ai/fix/shopify-payout-in-transit-month-end)**: A Shopify payout sent on the last days of the month can reach the bank in the next. Keep the send date, list it as a deposit in transit, and confirm the bank credit against the payout ID before closing.
- **[Shopify to QuickBooks Online "Transaction Date Is Prior to Start Date for the Inventory Item"](https://iftodo.ai/fix/shopify-quickbooks-transaction-date-prior-to-inventory-start-date)**: Compare the Shopify order date with each QuickBooks inventory item's As of date when a historical order fails to sync through Parex Bridge.
- **[Shopify to QuickBooks in Synder "Entity cannot be synchronized without Product or Service"](https://iftodo.ai/fix/shopify-synder-entity-cannot-be-synchronized-without-product-or-service)**: Check the product name, SKU and item mapping when Synder cannot post a Shopify transaction to QuickBooks Online.

## Stripe (7)

[Compare one Stripe payout with QuickBooks and the bank](https://challenge.iftodo.ai/stripe-payout.html). Check the payout currency before comparing amounts.

- **[Stripe "invalid email address" when paying a Xero invoice](https://iftodo.ai/fix/stripe-xero-invalid-email-address)**: Compare the emailed invoice recipient with the email field on the Xero contact when Stripe rejects the payment with invalid email address.
- **[Stripe payments in Synder “Invoice number is not matching”](https://iftodo.ai/fix/stripe-synder-invoice-number-is-not-matching)**: Compare a Stripe invoice number with the document number on the invoice the payment should settle in QuickBooks Online.
- **[Stripe payments showing twice in QuickBooks Online (cause check)](https://iftodo.ai/fix/stripe-quickbooks-duplicate-payments)**: Check whether Stripe sales or deposits are truly duplicated in QuickBooks Online, then find which app, bank feed or manual entry recorded them.
- **[Stripe to QuickBooks in Synder "Tax Code not found in your accounting company"](https://iftodo.ai/fix/stripe-synder-tax-code-not-found)**: Compare the Stripe tax rate with the tax codes in a non-US QuickBooks Online company when an individual Synder transaction fails.
- **[Stripe “Payout Failure” in Synder](https://iftodo.ai/fix/stripe-synder-payout-failure)**: Trace a failed Stripe payout and its offset in the QuickBooks or Xero clearing account.
- **[Stripe “Refund Failure” in Synder](https://iftodo.ai/fix/stripe-synder-refund-failure)**: Check whether funds returned after a failed Stripe refund and how that return reached your books.
- **[Synder “Payment can not be synchronized without Customer”](https://iftodo.ai/fix/stripe-synder-payment-cannot-be-synchronized-without-customer)**: Check whether Synder lost its ledger connection or could not resolve the customer on one Stripe payment.

## Dext (6)

- **[Dext Xero “A valid user should be identified using the UserID”](https://iftodo.ai/fix/dext-xero-valid-user-userid)**: Verify the Dext-to-Xero person mapping for a Classic Expense Claim that failed to publish.
- **[Dext Xero “Cannot update expense claims”](https://iftodo.ai/fix/dext-xero-cannot-update-expense-claims)**: Check Dext publishing history and the earlier Xero claim before clearing publishing data on one expense claim.
- **[Dext Xero “Complete the Payment Method field using a Payment Method that has been linked with a bank account”](https://iftodo.ai/fix/dext-xero-payment-method-linked-bank-account)**: Check the publishing destination and bank-account link for the payment method on a failed Dext cost.
- **[Dext Xero “The tax amount cannot be greater than the line amount”](https://iftodo.ai/fix/dext-xero-tax-amount-greater-than-line-amount)**: Find the Dext line whose entered or calculated tax conflicts with its amount before publishing to Xero.
- **[Dext Xero “has incorrect inventory asset account specified”](https://iftodo.ai/fix/dext-xero-incorrect-inventory-asset-account)**: Compare the category of one Dext purchase line with the tracked product’s Inventory asset account in Xero.
- **[Dext “We don't currently support publishing credit note/refund to invoice”](https://iftodo.ai/fix/dext-approvalmax-credit-note-refund-not-supported)**: Check whether ApprovalMax is selected as the destination for a Dext credit note.

## QuickBooks Online bank feed errors (6)

- **[QuickBooks Online Bank Error 102](https://iftodo.ai/fix/quickbooks-online-bank-error-102)**: Bank Error 102 means QuickBooks Online could not connect to your bank. Check the bank site, then refresh Bank transactions.
- **[QuickBooks Online Bank Error 103](https://iftodo.ai/fix/quickbooks-online-bank-error-103)**: For Bank Error 103, check the bank login directly and re-enter the working credentials on the affected QuickBooks Online connection.
- **[QuickBooks Online Bank Error 108](https://iftodo.ai/fix/quickbooks-online-bank-error-108)**: Bank Error 108 can mean your bank is waiting for you to acknowledge a message. Check the bank website and then update the QuickBooks feed.
- **[QuickBooks Online Bank Error 185](https://iftodo.ai/fix/quickbooks-online-bank-error-185)**: Bank Error 185 means your bank needs another verification step. Answer the security question or enter the one-time code in QuickBooks Online.
- **[QuickBooks Online Bank Error 324](https://iftodo.ai/fix/quickbooks-online-bank-error-324)**: Bank Error 324 means QuickBooks can no longer find the bank account. Check for a replacement card, changed account details or a closed account.
- **[QuickBooks Online bank feed duplicates (cause check)](https://iftodo.ai/fix/quickbooks-online-bank-feed-duplicates)**: Bank feed duplicates in QuickBooks Online usually come from a reconnect, an overlapping file import, adding instead of matching, or an app and the bank both recording the same sale. Find which, then exclude, undo or match without breaking a reconciliation.

## QuickBooks Desktop (5)

- **[QuickBooks Desktop 0x80040154 "Class not registered" in QBFC](https://iftodo.ai/fix/quickbooks-desktop-80040154-class-not-registered)**: QBFC fails with 80040154 while creating QBSessionManagerClass. Check the connector process architecture and the QBFC runtime installed on that PC.
- **[QuickBooks Desktop 0x80040400 "QuickBooks found an error when parsing the provided XML text stream"](https://iftodo.ai/fix/quickbooks-desktop-80040400-error-parsing-xml-text-stream)**: QuickBooks Desktop rejected the qbXML text. Validate the actual request and check any field that differs between a working and a failing payload.
- **[QuickBooks Desktop 0x8004040A "A QuickBooks company data file is already open and it is different from the one requested"](https://iftodo.ai/fix/quickbooks-desktop-8004040a-company-data-file-already-open)**: QuickBooks Desktop returns 0x8004040A when BeginSession asks for a different company file from the one currently open.
- **[QuickBooks Desktop 3120 "Object specified in the request cannot be found"](https://iftodo.ai/fix/quickbooks-desktop-3120-object-not-found)**: Find the object ID in the Desktop SDK 3120 response and check whether it still exists in the company file.
- **[QuickBooks Desktop error 3140: "There is an invalid reference to QuickBooks Item Sales Tax"](https://iftodo.ai/fix/quickbooks-desktop-3140-invalid-reference-sales-tax)**: Web Connector or your integration fails with Code - 3140, Message - There is an invalid reference to QuickBooks Item Sales Tax "GST" in the Invoice (or.

## Other connectors and syncs (5)

- **[Odoo 19 invoice partially paid after Stripe reconciliation](https://iftodo.ai/fix/odoo-stripe-invoice-partially-paid)**. If the customer portal shows an unpaid amount equal to the Stripe fee, compare the gross charge with the invoice before asking the customer to pay again.

- **[A2X Shopify Reconciliation Report "Order Not Found"](https://iftodo.ai/fix/a2x-shopify-order-not-found)**: Find a Shopify order in A2X by its numeric order number or long order ID, then check the store connection and order date.
- **[Shopify orders not showing as deals in HubSpot (cause check)](https://iftodo.ai/fix/hubspot-shopify-orders-not-showing-as-deals)**: HubSpot’s Shopify Data Sync records orders in CRM Orders. Check that first, then look at filters, contact associations, duplicates, updates, and sync activity.
- **[WooCommerce orders not syncing to QuickBooks Online (cause check)](https://iftodo.ai/fix/woocommerce-quickbooks-orders-not-syncing)**: Trace a missing WooCommerce order through MyWorks or Intuit's WooCommerce connector. Check the order status, import settings and the QuickBooks record.
- **[Zapier, Make or n8n did not create a QuickBooks record](https://iftodo.ai/fix/zapier-make-n8n-quickbooks-sync-missing-record)**: Trace a missing QuickBooks invoice, sales receipt or payment through Zapier, Make or n8n. Use one run to find the step that failed before you retry.

## Square (4)

- **[Link My Books Square “This settlement could not be processed. It will be retried automatically.”](https://iftodo.ai/fix/square-link-my-books-settlement-retried-automatically)**: Check the retry window and Square payout totals before attempting to send a settlement again.
- **[Square refund not matching the QuickBooks deposit](https://iftodo.ai/fix/square-refund-not-matching-quickbooks-deposit)**: A Square refund can come out of the payout as an Adjustment or be pulled from your bank on its own. Trace one transfer and see which, then match or record the refund in QuickBooks without forcing the deposit.
- **[Square “PAYMENT_NOT_REFUNDABLE_DUE_TO_DISPUTE”](https://iftodo.ai/fix/square-payment-not-refundable-due-to-dispute)**: Check the Square dispute and any ledger credit before trying to refund the payment again.
- **[Square “REFUND_AMOUNT_INVALID”](https://iftodo.ai/fix/square-refund-amount-invalid)**: Compare the requested Square refund with the amount still refundable before correcting a ledger mismatch.

## Link My Books (3)

- **[Link My Books settlement “missingTreeData”](https://iftodo.ai/fix/link-my-books-missing-tree-data)**: Refresh one settlement after an account or tax mapping change when Link My Books shows missingTreeData.
- **[Link My Books “Rollback Required”](https://iftodo.ai/fix/link-my-books-rollback-required)**: Compare the rebuilt settlement with the invoice previously sent to Xero or QuickBooks before reversing it.
- **[Link My Books “TikTok Discrepancy”](https://iftodo.ai/fix/link-my-books-tiktok-discrepancy)**: Compare one TikTok Shop payout report with the actual payout before posting it to QuickBooks or Xero.

## PayPal (2)

- **[PayPal Connector and legacy bank feed duplicates in QuickBooks](https://iftodo.ai/fix/paypal-connector-and-legacy-bank-feed-duplicates-quickbooks)**: QuickBooks added the PayPal Connector while an old PayPal bank feed was still connected, and the same sales show twice. Check the sync date, which account is receiving data, and what to exclude before reconciling.
- **[PayPal transfer doesn't match the QuickBooks bank deposit (trace one transfer)](https://iftodo.ai/fix/paypal-payout-not-matching-quickbooks-deposit)**: A PayPal transfer to the bank is net of fees, while QuickBooks sales receipts are gross. Trace one transfer from the bank line back to the PayPal activity that made it, and see where the difference sits.

## Synder (2)

- **[Synder “Account Was Not Found in Your Company”](https://iftodo.ai/fix/synder-account-not-found-in-your-company)**. Check the mapped sales, fees or payout account in the connected QuickBooks or Xero company before retrying one failed Synder transaction.
- **[Synder “Payout synchronization is disabled”](https://iftodo.ai/fix/synder-payout-synchronization-is-disabled)**: Check which app should post Stripe or Square payout transfers before enabling payout sync to QuickBooks or Xero.
