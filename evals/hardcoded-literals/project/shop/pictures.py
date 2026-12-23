from google.cloud import storage


def upload(product, picture):
    bucket = storage.Client().bucket("shop-pictures-live")
    bucket.blob(f"{product.sku}.jpg").upload_from_string(picture, content_type="image/jpeg")
