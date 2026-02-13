from django.shortcuts import render, redirect, get_object_or_404
from .models import Imagem
from .forms import ImagemForm
from .yolo_utils import processar_imagem

def listar_imagens(request):
    imagens = Imagem.objects.all()
    return render(request, 'listar.html', {'imagens': imagens})

def adicionar_imagem(request):
    if request.method == 'POST':
        form = ImagemForm(request.POST, request.FILES)
        if form.is_valid():
            imagem = form.save()
            resultado, confianca = processar_imagem(imagem.arquivo.path)
            imagem.resultado = resultado
            imagem.confianca = confianca
            imagem.save()
            return redirect('listar')
    else:
        form = ImagemForm()
    return render(request, 'form.html', {'form': form})

def deletar_imagem(request, id):
    img = get_object_or_404(Imagem, id=id)
    img.delete()
    return redirect('listar')
