from flask import request
from flask_restful import Resource
from db import db
from schemas import ProductSchema
from utils import CloudinaryHelper
from models import ProductModel
from pydantic import ValidationError

cloudinary_helper = CloudinaryHelper()

class ProductResource(Resource):
    def post(self):
        try:
            data = request.form
            # name=data["name"], description=data["description"]
            validated_data = ProductSchema(**data)
            image = request.files.get("image")

            if not image:
                return {
                    "msg": "La imagen es obligatoria"
                }, 400

            # secure_url, public_id = cloudinary_helper.upload_images(image)

            # if not secure_url:
            #     return {
            #         "msg": "Error al subir la imagen"
            #     }, 400

            full_url = cloudinary_helper.get_full_url(public_id="imagen_pendiente")

            new_product = ProductModel(
            name=validated_data.name,
            code="P-00",
            description=validated_data.description,
            image="imagen_pendiente",
            brand=validated_data.brand,
            price=validated_data.price,
            stock=validated_data.stock,
            category_id=validated_data.category_id
            )

            db.session.add(new_product)
            db.session.commit()

            return {
            "msg": "Imagen subida exitosamente"
            }

        except ValidationError as e:
            return {
            "msg": e.errors()
            }, 400
        
        except Exception as e:
            print(str(e))
            return {
            "msg": "Hubo un error en el servidor"
            }, 500

        def get(self):
            try:
                products = productModel.query.filter_by(is_active=True).all()

                reponse = []

                for product in products:
                    reponse.append(product.to_json())

                    return response
            except Exception as e:
                    return {
                        "msg": "Hubo un error en el servidor"
                    }, 500