
from django.db import models
from django.utils import timezone
from Ecommerce.settings import AUTH_USER_MODEL


# Create your models here.

class Product(models.Model):
    name =models.CharField(max_length=128)
    slug=models.SlugField(max_length=128)
    price=models.FloatField(default=0.0)
    stock=models.IntegerField(default=0)
    #On met blank=true pour que l'utilisateur ne soit pas obliger de donner une description
    description=models.TextField(blank=True)
    thumbnail=models.ImageField(upload_to="products", blank=True, null=True)
    

    
    def __str__(self):
        return self.name
    

# def get_absolute_url(self):
#     return reverse("product", kwargs={"slug":self.slug})
class Order(models.Model):
    #la suppression d'un utilisateur entraine egalement la suppression de ses articles
    user=models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE)
    product=models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)
    ordered=models.BooleanField(default=False)
    orderd_date=models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.product.name}({self.quantity})"
    
class Cart(models.Model):
    user=models.OneToOneField(AUTH_USER_MODEL, on_delete=models.CASCADE)
    orders=models.ManyToManyField(Order)

    def __str__(self):
        return f"{self.user.username}"
    
    def delete(self, *args, **kwargs):
        for order in self.orders.all():
            order.ordered = True
            order.ordered_time = timezone.now()
            order.save()
        self.orders.clear()
        return super().delete(*args, *kwargs)

    