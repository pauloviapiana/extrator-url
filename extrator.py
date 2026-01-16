import re

class ExtratorURL:
    def __init__(self, url):
        self.url = self.sanitiza_url(url)
        self.valida_url()

    def sanitiza_url(self, url):
        if type(url) == str:
            return url.strip()

    def valida_url(self):
        if not self.url:
            raise ValueError("A URL está vazia")
        padrao_url = re.compile('(http(s)?://)?(www.)?bytebank.com(.br)?/cambio')
        match = padrao_url.match(self.url)
        if not match:
            raise ValueError('a URL não é valida')
        
    def get_url_base(self):
        indice_interrogacao = self.url.find('?')
        url_base = self.url[:indice_interrogacao]
        return url_base

    def get_url_parametros(self):
        indice_interrogacao = self.url.find('?')
        url_parametros = self.url[indice_interrogacao+1:]
        return url_parametros
    
    def get_valor_parametro(self, parametro_busca):
        indice_parametro = self.get_url_parametros().find(parametro_busca)
        indice_valor = indice_parametro + len(parametro_busca) + 1
        indice_e_comercial = self.get_url_parametros().find('&', indice_valor)
        if indice_e_comercial == -1:
            valor = self.get_url_parametros()[indice_valor:]
        else:
            valor = self.get_url_parametros()[indice_valor:indice_e_comercial]
        print(valor)
        return valor
    
    def __len__(self):
        return len(self.url)
    
    def __str__(self):
        return f'{self.url}\nURL base:{self.get_url_base()}\nURL parametros:{self.get_url_parametros()}' 

    def __eq__(self, other):
        return self.url == other.url

url = "http://bytebank.com/cambio?quantidade=100&moedaOrigem=real&moedaDestino=dolar"
extrator_url = ExtratorURL(url)

VALOR_DOLAR = 5.50
moeda_origem = extrator_url.get_valor_parametro('moedaOrigem')
moeda_destino = extrator_url.get_valor_parametro('moedaDestino')
valor_quantidade = extrator_url.get_valor_parametro("quantidade")

if moeda_origem == 'real' and moeda_destino == 'dolar':
    valor_conversao = int(valor_quantidade) / VALOR_DOLAR
    print(f'O valor de R$ {valor_quantidade} é igual a ${valor_conversao:.2f}')
elif moeda_origem == 'dolar' and moeda_destino == 'real':
    valor_conversao = int(valor_quantidade) * VALOR_DOLAR
    print(f'O valor de ${valor_quantidade} é igual a R${valor_conversao:.2f}')
else:
    print(f'Cambio de {moeda_origem} para {moeda_destino} não está disponível')

#def __len__
# print(len(extrator_url))

#def __str__
# print(extrator_url)

#def __eq__
# extrator_url_2 = ExtratorURL(url)
# print(extrator_url == extrator_url_2)

# print(dir(extrator_url))
