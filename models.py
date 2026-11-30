

from django.db import models

class Users(models.Model):
    id = models.AutoField(primary_key=True)
    username= models.CharField(max_length=100)
    email= models.CharField(max_length=100)
    pin= models.IntegerField()
    fingerprint=models.CharField(max_length=255)

    class Meta:
        db_table = "users"

class Login(models.Model):
   id = models.AutoField(primary_key=True)
   email =models.CharField(max_length=100)
   pin= models.IntegerField()
   fingerprint=models.CharField(max_length=255)

   class Meta:
        db_table = "login"


class Setting(models.Model):
    id = models.AutoField(primary_key=True)
    contact_email = models.CharField(max_length=100)
    contact_name = models.CharField(max_length=100)

    class Meta:
        db_table = "settings"
class Help(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    create_at = models.DateTimeField(max_length=100)
    update_at = models.DateTimeField(max_length=100)
    status = models.SmallIntegerField()
    description = models.TextField(max_length=100)
    type = models.CharField(max_length=100)
    class Meta:
        db_table = "helps"
class Accountdetails(models.Model):
    id = models.AutoField(primary_key=True)
    ifsc= models.CharField(max_length=100)
    accountno= models.CharField(max_length=100)
    bankname= models.CharField(max_length=100)

    class Meta:
        db_table = "accountdetails"
class Payment(models.Model):
    id = models.AutoField(primary_key=True)
    enteramount= models.IntegerField()
    fingerprint=models.CharField(max_length=255)
    user_id=models.IntegerField()
    class Meta:
        db_table = "payments"
            

    

    
