from rest_framework.decorators import api_view
from rest_framework.response import Response



data = [
    {
        
        "id":101,
        "name":"pani puri",
        "price":10,
        "image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcThSw4FdyMuOkYkcrYxBOMKshkByFQCyttWJWp5xBEujQ&s=10"
    },

    {
        "id":102,
        "name":"pav bhaji",
        "price":12,
        "image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQL0V5PnYV7GQipZWlQGGOx5pW5efIXz8KRa8txktoESgtLO5rogtfaovMR&s=10"

    }
]



@api_view(['GET'])
def getAllMenuItems(request):
    return Response({
        'status': 'Success!',
        'res': data,
        'data': data
    })

@api_view(['GET'])
def getOneMenuItem(request, id):
    dataFound = None
    
    for i in data:
        if i['id'] == id:
            dataFound = i
            break

    return Response({
        'status': 'Success!',
        'res': dataFound,
        'data': dataFound
    })

@api_view(['POST'])
def addItem(request):
    newItem = request.data  
    newItem['id'] = (data[-1]['id'] + 1) if data else 101
    data.append(newItem)

    return Response({
        'status': 'Success!',
        'res': data[-1],
        'data': data[-1]
    })
     