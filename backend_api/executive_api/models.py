from django.db import models


class Customer(models.Model):
    customer_id = models.CharField(max_length=50, unique=True)
    customer_name = models.CharField(max_length=255)
    region = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    segment = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name


class Product(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    product_name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    subcategory = models.CharField(max_length=100)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    cost_price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.product_name


class Warehouse(models.Model):
    warehouse_code = models.CharField(max_length=50, unique=True)
    warehouse_name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    manager_name = models.CharField(max_length=255)

    def __str__(self):
        return self.warehouse_name


class SalesRecord(models.Model):
    order_id = models.CharField(max_length=100, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)

    quantity = models.IntegerField()
    revenue = models.DecimalField(max_digits=14, decimal_places=2)
    profit = models.DecimalField(max_digits=14, decimal_places=2)

    order_date = models.DateField()
    delivery_date = models.DateField()

    def __str__(self):
        return self.order_id


class KPISnapshot(models.Model):
    snapshot_date = models.DateField()
    total_sales = models.DecimalField(max_digits=14, decimal_places=2)
    total_profit = models.DecimalField(max_digits=14, decimal_places=2)
    total_orders = models.IntegerField()
    active_customers = models.IntegerField()

    def __str__(self):
        return str(self.snapshot_date)