from django.db.models import Q
from django.views.generic import ListView

from shop.models import CategoriesModel, ProductsModel, BrandsModel, SizesModel, ColorsModel


class ShopListView(ListView):
    model = ProductsModel
    template_name = 'shop/shop.html'
    context_object_name = 'products'
    paginate_by = 12
    ordering = ['-created_at']

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q')
        # brand = self.request.get('cat')
        # if brand:
        #     qs = qs.filter()
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['brands'] = BrandsModel.objects.all()
        context["categories"] = CategoriesModel.objects.all()
        context["sizes"] = SizesModel.objects.all()
        context["colors"] = ColorsModel.objects.all()
        return context