# 🕵️ Detector de "Quem não segue de volta" (Instagram)

Este script em Python analisa os dados exportados do Instagram para identificar quais contas você segue, mas que não te seguem de volta.

## 📋 Pré-requisitos

Antes de começar, você precisa ter instalado no seu computador:

* **Python 3.x** (Certifique-se de marcar a opção "Add Python to PATH" durante a instalação).
* **VS Code** (ou outro editor de código).

## 📥 Como baixar os dados do Instagram

Para que o script funcione, você precisa exportar seus dados corretamente seguindo este passo a passo:

1.  Acesse `instagram.com`e faça login.
2.  Vá em **Mais** (três riscos no canto inferior esquerdo) > **Configurações**.
3.  Clique em **Central de Contas** > **Suas informações e permissões**.
4.  Clique em **Exportar suas informações** > **Criar exportação**.
5.  Selecione a conta do Instagram que deseja verificar e clique em **Exportar para dispositivo**.
6.  Escolha a  **Personalizar informações** (não exporte tudo).

**Filtrando:**
* No tópico "Conexões", marque apenas a opção **Seguidores e seguindo**.
* Desmarque todas as outras caixas (isso torna o download mais rápido e o arquivo mais limpo).

**Configurações do Arquivo:**
* Intervalo de datas: Selecione **"Desde o início"** (All time).
* Formato: ⚠️ **Selecione JSON**. (Não use HTML, pois o script foi ajustado para JSON).
* Clique em **Iniciar exportação**.

> Aguarde a notificação no seu e-mail (pode levar cerca de 5 a 10 minutos, dependendo da quantidade de seguidores).

## 🚀 Configuração Rápida

### 1. Selecionar o Interpretador Python
Como você já tem o Python instalado, garanta que o VS Code está usando a versão correta:

1.  Abra o arquivo `verificador.py` no VS Code.
2.  Olhe para o canto inferior direito da janela do VS Code.
3.  Clique na versão do Python (ex: 3.x.x) e certifique-se de selecionar a versão "Global" ou recomendada do Windows, evitando opções que dizem "MSYS2" ou "MinGW".

### 2. Instalar Dependências
Abra o terminal do VS Code (`Ctrl + j`) e instale a biblioteca necessária (caso o script ainda use processamento avançado, embora JSON seja nativo):

```bash
pip install beautifulsoup4
````

### 📂 Organização dos Arquivos (Importante!)
O script está configurado para ler os dados de uma pasta específica. Após baixar e extrair o ZIP do Instagram, adicione os arquivos followers_1 e following organizando assim:
```bash
MEU_PROJETO/
│
├── verificador.py             # (Seu código Python)
│
└── arquivosJson/            # <--- Adicione os arquivos json aqui
    ├── following.json      # Arquivo JSON de quem você segue
    └── followers_1.json    # Arquivo JSON de quem te segue
```
Atenção: Certifique-se de que os arquivos extraídos estejam dentro da pasta correta e com os nomes que o script espera.

### ▶️ Como Rodar
Certifique-se de que os arquivos .json estão na pasta indicada.

No terminal, execute:

```bash
python verificador.py
```
### 📤 Resultados
Após rodar o script, ele irá gerar na mesma pasta raiz o arquivo:

**nao_seguem_de_volta.txt**: A lista final contendo os usuários que você segue, mas não te seguem de volta.

### ⚠️ Observação Importante sobre o Resultado
No arquivo final, podem aparecer nomes de usuários que você não consegue encontrar ao pesquisar no Instagram. Isso acontece porque:

* O usuário pode ter bloqueado você.

* O usuário pode ter desativado a conta.

Nesses casos, o registro ainda existe nos dados do Instagram, mas como a conta está inacessível, você não aparecerá mais na lista de seguidores deles (e nem eles na sua), gerando esse "falso positivo". Pode desconsiderar esses usuários.