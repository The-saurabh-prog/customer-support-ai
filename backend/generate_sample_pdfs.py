from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = ROOT / "knowledge_base"
KNOWLEDGE_DIR.mkdir(parents=True, exist_ok=True)

styles = getSampleStyleSheet()
body_style = styles["BodyText"]
body_style.fontSize = 10
body_style.leading = 14


def build_pdf(filename: str, title: str, body: str) -> None:
    path = KNOWLEDGE_DIR / filename
    doc = SimpleDocTemplate(str(path), pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    paragraphs = [Paragraph(title, styles["Title"]), Spacer(1, 12)]
    paragraphs.extend([Paragraph(p.strip(), body_style) for p in body.split("\n\n") if p.strip()])
    doc.build(paragraphs)


faq = """TechMart Electronics is a fictional electronics company that sells laptops, tablets, smart home accessories, and audio gear online and through authorized retail partners. Customers can create an account, track orders, update shipping details, and ask support questions by email or live chat. Our support team responds Monday through Friday from 8:00 a.m. to 8:00 p.m. local time. For general questions, customers can email support@techmart.example or use the Help Center portal. Account help includes password resets, order history review, and billing updates. Customers who need assistance with a product setup can also request a callback from a support specialist. Our standard response window is one business day for most account-related questions and two business days for complex technical issues.

Common questions include whether TechMart offers international shipping, whether products include a warranty, and how to troubleshoot a device that will not power on. We recommend checking the charger, confirming the power outlet, and inspecting the device's charging port for debris before contacting support. Customers can also view current return eligibility in the Orders section of the account dashboard. For product-specific questions, support agents can look up purchase dates, serial numbers, and warranty coverage to provide faster guidance. TechMart customers are encouraged to keep receipts and order confirmation emails so service requests are processed quickly.
"""

refund = """Refunds are available for most unused products returned within 30 days of delivery. Products that have been opened, used, or damaged by the customer may be eligible for a partial refund or exchange depending on the item and condition. Digital subscriptions, gift cards, and personalized products are not refundable unless the service failed or the order was canceled before activation. Customers must request a return authorization through the support portal or by email before sending any item back. Once approved, TechMart provides a prepaid return label for eligible orders in the continental United States. Refunds are processed to the original payment method within 5 to 10 business days after the returned item is inspected.

Items that are defective or damaged on arrival may be replaced at no extra cost if the issue is reported within 7 days of delivery. If a product is covered by warranty, support may offer a repair or replacement rather than a refund. Customers should retain packaging and accessories until the return is fully finalized. TechMart may ask for photos of the damage or a short troubleshooting report before approving a refund. Refund requests that do not meet the policy conditions may be denied, but support can explain the next available options.
"""

shipping = """Standard shipping typically arrives in 4 to 6 business days for orders shipped within the continental United States. Expedited shipping is available for 2 business day delivery and costs an additional fee based on the order total. Orders over $200 receive free standard shipping, while smaller orders pay a flat shipping fee of $6.99. Orders are shipped from TechMart warehouses in Nevada and Ohio, and tracking information is emailed as soon as the parcel leaves the warehouse. Customers can also view live tracking in the account dashboard under Recent Orders.

International shipping takes 7 to 14 business days depending on customs processing and the destination country. Duties and import taxes may be charged by the destination country and are the customer's responsibility. TechMart does not guarantee delivery dates for international orders during peak holiday periods. If a package is marked lost or delayed by the carrier, customers should contact support with the order number so the team can open a trace request. Delivery addresses can be edited before shipment, but not after the shipment is labeled for carrier pickup.
"""

warranty = """TechMart Electronics offers a standard one-year limited warranty on most laptops, tablets, and monitors. Smart home accessories such as speakers, routers, and cameras are covered for one year from purchase date, while headphones and earbuds are covered for six months. The warranty covers defects in materials or workmanship that appear under normal use. It does not cover accidental damage, liquid exposure, misuse, unauthorized repairs, or cosmetic wear such as scratches and dents. Customers who believe a product is defective may contact support and provide the order number and serial number.

Under warranty coverage, TechMart may repair, replace, or refund the product if the defect cannot be fixed in a reasonable number of attempts. Warranty claims are usually processed within 3 to 5 business days after proof of purchase and troubleshooting details are received. Customers should keep the original packaging and proof of purchase for faster claim handling. Products purchased from authorized resellers are eligible for the same warranty if the original order is verified. Extended protection plans are also available for select premium laptops and smart home bundles for an additional monthly fee.
"""

pricing = """TechMart offers a range of consumer electronics at competitive pricing. A standard laptop starts at $799, a tablet starts at $399, and a premium audio headset starts at $149. Smart home starter bundles, including a hub, camera, and two sensors, are available for $249. Subscription plans include Basic Support for $9.99 per month, Premium Support for $19.99 per month, and Pro Care for $39.99 per month. Premium Support includes priority support, extended warranty coverage, and free shipping on all orders for one year. Pro Care adds accelerated repair turnaround and annual device health checks.

Customers can choose between one-time purchases and subscription plans depending on their needs. Business customers may also request custom quotes for bulk orders of laptops and tablets. TechMart prices are reviewed monthly and may change during seasonal promotions. Promotional discounts are usually applied automatically at checkout, but support can confirm whether a code is active. Customers who purchase a subscription plan are billed monthly unless they choose an annual plan at checkout.
"""

manual = """The TechMart SmartHub 2 device is a compact home hub that connects to lights, cameras, and speakers. The setup process begins by placing the device near a Wi-Fi router and plugging it into a wall adapter. The status light turns blue when the device is ready to pair. Customers should download the TechMart Home app, sign in to the account, and tap Add Device to begin the connection. If the hub does not appear in the app, users should restart the router, unplug the hub for 30 seconds, and try pairing again. A stable 2.4 GHz Wi-Fi connection is recommended for the first setup.

Common troubleshooting steps include checking the power cable, confirming the app has permission to use Bluetooth, and ensuring the device firmware is current. If the screen remains blank or the device will not turn on, try a different wall outlet and inspect the charger for damage. If the SmartHub still fails to start, support can help verify whether the power adapter or internal board needs service. TechMart recommends keeping the hub in a ventilated area and updating the app regularly to avoid compatibility problems. The device can be reset by holding the Setup button for 10 seconds until the light flashes red, then reconnecting it to the account.
"""

files = [
    ("FAQ.pdf", "TechMart Electronics FAQ", faq),
    ("RefundPolicy.pdf", "TechMart Electronics Refund Policy", refund),
    ("ShippingPolicy.pdf", "TechMart Electronics Shipping Policy", shipping),
    ("Warranty.pdf", "TechMart Electronics Warranty Policy", warranty),
    ("Pricing.pdf", "TechMart Electronics Pricing and Plans", pricing),
    ("UserManual.pdf", "TechMart Electronics User Manual", manual),
]

for filename, title, body in files:
    build_pdf(filename, title, body)

print("Generated PDFs:")
for filename, *_ in files:
    print(f"- {filename}")
