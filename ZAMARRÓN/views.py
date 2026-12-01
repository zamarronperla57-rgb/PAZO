from django.shortcuts import render

def inicio (request):
    return render(request, 'ZAMARRÓN/inicio.html')
def registro(request):
    if request.method == 'POST':
        Nombre = request.POST.get('Nombre')
        Apellido_Paterno = request.POST.get('Apellido_Paterno')
        Apellido_Materno = request.POST.get('Apellido_Materno')
        Edad = request.POST.get('Edad')
        Genero = request.POST.get('Genero')
        Intereses = request.POST.getlist('Intereses')

        print("DATOS REGISTRADOS:")
        print("Nombre:", Nombre)
        print("Apellido_Paterno:", Apellido_Paterno)
        print("Apellido_Materno:", Apellido_Materno)
        print("Edad:", Edad)
        print("Genero:", Genero)
        print("INTERESES:", Intereses)

    return render(request, 'ZAMARRÓN/formregistro.html')
def Baile (request):
    if request.method == 'POST':
      te_gusta = request.POST.getlist('¿Te gusta bailar?')
      sabes_bailar = request.POST.get("¿Consideras que sabes bailar?")
      grupo_academia = request.POST.get("¿Te gustaría formar parte de algún grupo o academia de Baile?")
      tipos_baile = request.POST.getlist( '¿Qué tipos de baile te gustan?')
      clases = request.POST.getlist('De las opciones anteriores, ¿Cuáles clases quisieras tomar?')
      por_que = request. POST.get("¿Por qué quieres tomar estas clase(s)?")
      email = request. POST.get("Si te quieres anotar, déjanos tu correo email")
      edad = request. POST.get('¿Qué edad tienes?')
      fecha = request. POST.get('¿En qué fecha te gustaría empezar tus clases?')

      print ("DATOS REGISTRADOS:")
      print("¿Te gusta bailar?",te_gusta)
      print("¿Consideras que sabes bailar?",sabes_bailar)
      print("¿Te gustaría formar parte de algún grupo o academia de Baile?",grupo_academia)
      print("¿Qué tipos de baile te gustan?",tipos_baile)
      print("De las opciones anteriores, ¿Cuáles clases quisieras tomar?",clases )
      print("Por qué quieres tomar estas clase(s)?",por_que )
      print("Si te quieres anotar, déjanos tu correo email",email)
      print("¿Qué edad tienes?",edad)
      print("¿En qué fecha te gustaría empezar tus clases?",fecha)

    return render(request, 'ZAMARRÓN/formBaile.html')



