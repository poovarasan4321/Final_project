from app.models import category




# why we are using the the file because each for everry page we want this information so we create for common infromation for this data
# miust be in dictionary format 
# step 1 --- create the function extract the information 
# step 2 --- register the settings.py --> app_name.file_name.function_name
# step 3 --- we can acces for all html file make sour {{key_name}}
# step 4 --- display the all information inside the key


def get_categories(request):
    #key ----category names------
    return {'key':category.objects.all()}