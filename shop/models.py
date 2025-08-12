from django.db import models
from base.models import BaseModel

class CategoriesModel(BaseModel):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name



class ColorsModel(BaseModel):
    name = models.CharField(max_length=20)
    code = models.CharField(max_length=30)

    class Meta:
        verbose_name = 'color'
        verbose_name_plural = 'colors'

    def __str__(self):
        return self.name



class SizesModel(BaseModel):
    size = models.CharField(max_length=10)


    class Meta:
        verbose_name = 'size'
        verbose_name_plural = 'sizes'

    def __str__(self):
        return self.size

class BrandsModel(BaseModel):
    name = models.CharField(max_length=35, unique=True)


    class Meta:
        verbose_name = 'brand'
        verbose_name_plural = 'brands'

    def __str__(self):
        return self.name

class ProductsModel(BaseModel):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(CategoriesModel, on_delete=models.CASCADE, related_name="categories")
    brand = models.ForeignKey(BrandsModel, on_delete=models.CASCADE, related_name="brands")
    color = models.ForeignKey(ColorsModel, on_delete=models.CASCADE, related_name="colors")
    size = models.ForeignKey(SizesModel, on_delete=models.CASCADE, related_name="sizes", null=True, blank=True)

    price = models.DecimalField(max_digits=30, decimal_places=3)
    quantity = models.PositiveSmallIntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.name