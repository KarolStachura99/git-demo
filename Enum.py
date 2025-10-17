from enum import Enum, auto

class Status(Enum):
    PENDING = auto()    
    SHIPPED = auto()    
    DELIVERED = auto()  
    CANCELLED = auto()  

def is_active(status: Status) -> bool:
    """Sprawdza, czy status jest aktywny (PENDING, SHIPPED, DELIVERED)."""
    return status in (Status.PENDING, Status.SHIPPED, Status.DELIVERED)

# --- Użycie i Testowanie ---
order_status_1 = Status.SHIPPED
print(f"Status zamówienia: {order_status_1.name}")
print(f"Czy status jest aktywny? {is_active(order_status_1)}")

order_status_2 = Status.CANCELLED
print(f"\nStatus zamówienia: {order_status_2.name}")
print(f"Czy status jest aktywny? {is_active(order_status_2)}")

print(f"\nWartość CANCELLED: {Status.CANCELLED.value}")
