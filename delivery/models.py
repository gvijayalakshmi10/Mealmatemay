from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length = 20)
    password = models.CharField(max_length = 20)
    email = models.CharField(max_length = 20)
    mobile = models.CharField(max_length = 10)
    address = models.CharField(max_length = 50)

    def __str__(self):
        return self.username

class Restaurant(models.Model):
    name = models.CharField(max_length = 20)
    picture = models.URLField(max_length = 200, default='https://lesroches.edu/wp-content/uploads/2022/08/Restaurant_business_plan_main.jpg')
    cuisine = models.CharField(max_length = 200)
    rating = models.FloatField()

class Item(models.Model):
  
    restaurant = models.ForeignKey(Restaurant, on_delete = models.CASCADE, related_name = "items")
    name = models.CharField(max_length = 100)
    description = models.CharField(max_length = 200)
    price = models.FloatField()
    vegeterian = models.BooleanField(default = False)
    picture = models.URLField(max_length=400, default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSHuxE54h1eCGbCaZge1_eQlmBEfw3IssPf_Q&s')

class Cart(models.Model):
    customer = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "cart")
    items = models.ManyToManyField("Item", related_name = "carts")
    def total_price(self):
        return sum(item.price for item in self.items.all())