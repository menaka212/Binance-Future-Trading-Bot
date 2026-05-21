from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .validators import validate_order
from .orders import place_order


def home(request):

    context = {}

    if request.method == "POST":

        try:

            symbol = request.POST.get("symbol")
            side = request.POST.get("side")
            order_type = request.POST.get("type")
            quantity = float(request.POST.get("quantity"))

            price = request.POST.get("price")

            if price:
                price = float(price)
            else:
                price = None

            validate_order(
                side,
                order_type,
                quantity,
                price
            )

            response = place_order(
                symbol,
                side,
                order_type,
                quantity,
                price
            )

            context["success"] = True
            context["response"] = response

        except Exception as e:

            context["error"] = str(e)

    return render(request, "bot/index.html", context)


@api_view(["POST"])
def create_order(request):

    try:

        data = request.data

        validate_order(
            data["side"],
            data["type"],
            data["quantity"],
            data.get("price")
        )

        response = place_order(
            data["symbol"],
            data["side"],
            data["type"],
            data["quantity"],
            data.get("price")
        )

        return Response({
            "success": True,
            "data": response
        })

    except Exception as e:

        return Response({
            "success": False,
            "error": str(e)
        })
import os


def logs_view(request):

    log_file = "logs/trading.log"

    logs = ""

    if os.path.exists(log_file):

        with open(log_file, "r") as file:
            logs = file.read()

    context = {
        "logs": logs
    }

    return render(request, "bot/logs.html", context)