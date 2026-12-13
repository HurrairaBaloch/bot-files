import logging, sys
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
log = logging.getLogger("shop")


class CardDeclined(Exception):
    pass


class Gateway:
    def charge(self, card, total):
        raise CardDeclined("card declined")


class Order:
    def __init__(self):
        self.id, self.card, self.total, self.status = 1042, "4000 0000 0000 0002", 59, "new"


gateway = Gateway()


def checkout_bad(order):
    try:
        gateway.charge(order.card, order.total)
    except Exception:
        pass
    order.status = "paid"
    return order


def checkout_fixed(order):
    try:
        gateway.charge(order.card, order.total)
    except CardDeclined:
        log.warning("payment declined for order %s", order.id)
        order.status = "payment_failed"
        return order
    order.status = "paid"
    return order


fn = checkout_bad if sys.argv[1] == "bad" else checkout_fixed
o = fn(Order())
print(f"order {o.id} status: {o.status}")
