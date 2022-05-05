def displayTVvars(request):
    jsonFromTV = request.get_json()

    bandLower = jsonFromTV.get("bandLower")

    return bandLower