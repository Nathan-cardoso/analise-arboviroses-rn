# Análise de dados de casos de Arboviroses no estado do Rio Grande do Norte  

#### Este repositório contém os dados e scripts utilizados na análise de casos de arboviroses no estado do Rio Grande do Norte.  

<div>
  <img src="https://github.com/Nathan-cardoso/analise-arboviroses-rn/blob/main/figuras/timeSeries.png" width="350" height="350">
  <p>Séries temporais para os casos de Dengue, Chikungunya e Zika, respectivamente.</p>
</div>

Este projeto foi realizado por meio de uma ação de pesquisa do grupo <a href="https://github.com/ldop-ufersa" target="blank">LDOP-UFERSA</a>.  

O principal objetivo da pesquisa é estudar os casos de arboviroses nas cidades do estado do RN, investigando os locais com maior número de ocorrências e desenvolvendo um sistema para notificar os agentes de saúde.  
O projeto presente neste repositório tem como função realizar a análise dos dados dos casos de arboviroses, bem como a criação dos *datasets* para alimentar o sistema.  

## Estrutura do repositório  

A estrutura de pastas do repositório está organizada da seguinte forma:  

<ul>
  <li><a href="https://github.com/Nathan-cardoso/analise-arboviroses-rn/tree/main/Boletins">Boletins</a> – pasta onde foram obtidos os dados para a coleta.</li>
  <li><a href="https://github.com/Nathan-cardoso/analise-arboviroses-rn/tree/main/dados">Dados</a> – pasta que contém os dados utilizados em cada script.</li>
  <li><a href="https://github.com/Nathan-cardoso/analise-arboviroses-rn/tree/main/figuras">Figuras</a> – pasta com as imagens geradas pelo Matplotlib.</li>
  <li><a href="https://github.com/Nathan-cardoso/analise-arboviroses-rn/tree/main/src">src</a> – pasta que contém todos os códigos.</li>
</ul>

Na pasta raiz, você encontra um script com a análise das séries temporais, incluindo uma visão sobre os dados ao longo do tempo, média móvel e sazonalidade, além do arquivo <a href="https://github.com/Nathan-cardoso/analise-arboviroses-rn/blob/main/requirements.txt">requirements.txt</a>, onde estão armazenadas todas as dependências do projeto e o artigo científico produzido diante essa análise.  

---

## Como executar  

Para rodar este projeto, recomenda-se utilizar um ambiente virtual (*venv*). Abaixo seguem as instruções para **Linux** e **Windows**:  

### 1. Clonar o repositório  

```bash
git clone https://github.com/Nathan-cardoso/analise-arboviroses-rn.git
cd analise-arboviroses-rn
```

### Linux

```bash

# Criar a venv
python3 -m venv venv

# Ativar a venv
source venv/bin/activate
```

---

### Windows
```bash
# Criar a venv
python -m venv venv

# Ativar a venv
venv\Scripts\activate
```
---

Agora com o venv ativado (provavelmente, irá aparecer o nome venv ao lado do seu terminal de linha de comandos)

execute o seguinte passo:

```bash
# Irá instalar todas as dependências do requirements. OBS: essa ação pode demorar alguns minutos
pip install -r requirements.txt

```

Agora você está pronto para executar os scripts e notebooks da análise :sunglasses:

### Dúvidas ou contribuições
Caso tenha encontrado algum erro, queira dar uma sugestão ou deseje contribuir para este projeto, será um prazer poder ouvi-lo.  
Entre em contato pelo e-mail abaixo:

```bash
nathancar.linhares77@gmail.com
```
Obrigado por ter lido até aqui. :alien: :v:
