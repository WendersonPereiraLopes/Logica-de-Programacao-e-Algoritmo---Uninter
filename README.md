# Logica  de Programação e Algoritmo - Uninter

 ![]( https://img.shields.io/badge/Projeto-App-red)  ![]( https://img.shields.io/badge/Status-Desenvolvido-blackgreen) ![]( https://img.shields.io/badge/Versão-v1.0-black) ![]( https://img.shields.io/badge/Linguagem-Python-blue) ![]( https://img.shields.io/badge/License-MIT-brown)


Este repositório tem como base o que foi desenvolvido no período letivo do curso de Engenharia de Software com soluções de própria autoria em linguagem Python na disciplina de Lógica de Programação e Algoritmo.

---
## 1. Caso 

### Enunciado:

Imagina-se que você é um dos programadores responsáveis pela construção de app de vendas para uma determinada empresa X que aceita cartões de crédito. Uma das estratégias de vendas dessa empresa X é cobrar um Juros maior conforme a quantidade de parcelas que o cliente desejar, conforme a listagem abaixo:

- Se a quantidade de parcelas for menor que 4, o Juros será de 0% (0 / 100);

- Se a quantidade de parcelas for maior ou igual que 4 e menor que 6, o Juros será de 4% (4 / 100);

- Se a quantidade de parcelas for maior ou igual que 6 e menor que 9, o Juros será de 8% (8 / 100);

- Se a quantidade de parcelas for maior ou igual que 9 e menor que 13, o Juros será de 16% (16 / 100);

- Se a quantidade de parcelas for maior ou igual que 13, o Juros será de 32% (32 / 100); 

O valor da parcela é calculado da seguinte maneira:

```text 
Valor da Parcela = Valor do Pedido x (1 x juros) / Quantidade de Parcelas
```

O valor total parcelado é calculado da seguinte maneira:

```text 
Valor Total do Parcelado = Valor da Parcela  x Qauntidade da Parcelas
```

### Solução:

A solução para o presente problema está no pasta `Codes`. 

Arquivo: `loja.py`

#### Imagem de Execução do Programa:

![loja](IMG/Loja.png)

---

## 2. Caso

### Enunciado:

Você e sua equipe de programadores foram contratados para desenvolver um app de vendas para uma loja que vende Marmitas de Bife Acebolado ou Filé de Frango. Você ficou com a parte de desenvolver a interface do cliente para retirada do produto.

A Loja possui seguinte relação:

- Tamanho P de Bife Acebolado (BA) custa 16 reais e o Filé de Frango (FF) custa 15 reais;
- Tamanho M de Bife Acebolado (BA) custa 18 reais e o Filé de Frango (FF) custa 17 reais;
- Tamanho G de Bife Acebolado (BA) custa 22 reais e o Filé de Frango (FF) custa 21 reais;

### Solução:

A solução para o presente problema está no pasta `Codes`. 

Arquivo: `pedido.py`

#### Imagem de Execução do Programa:

![Pedido](IMG/Pedido.png)

---

## 3. Caso

### Enunciado:

Você foi contratado para desenvolver um sistema de cobrança de serviços de uma fábrica que vende Camisetas em atacado. Você ficou com a parte de desenvolver a interface com o funcionário.

A Fábrica opera as vendas da seguinte maneira:

- Camiseta Manga Curta Simples (MCS), o valor unitário é de 1,80 real;
- Camiseta Manga Longa Simples (MLS), o valor unitário é de 2,10 reais;
- Camiseta Manga Curta Com Estampa (MCE), o valor unitário é de 2,90 reais; 
- Camiseta Manga Longa Com Estampa (MLE), o valor unitário é de 3,20 reais; 

    - Se número de camisetas for menor que 20 não há desconto na venda;
    - Se número de camisetas for igual ou maior que 20 e menor que 200, o desconto será de 5%;
    - Se número de camisetas for igual ou maior que 200 e menor que 2000, o desconto será de 7%;
    - Se número de camisetas for igual ou maior que 2000 e menor ou igual que 20000, o desconto será de 12%;
    - Se número de camisetas for maior que 20000, não é aceito pedidos nessa quantidade de camisetas;
        - Para o adicional de frete por transportadora (1) é cobrado um valor extra de 100 reais;
        - Para o adicional de frete por Sedex (2) é cobrado um valor extra de 200 reais;
        - Para o adicional de retirar o pedido na fábrica (0) é cobrado um valor extra de 0 reais;

O valor final da conta é calculado da seguinte maneira:

```text 
total = (modelo x num_camisetas) + frete
```

### Solução:

A solução para o presente problema está no pasta `Codes`. 

Arquivo: `fabrica.py`

#### Imagem de Execução do Programa:

![Fabrica](IMG/Fabrica.png)

---

## Caso 4 

### Enunciado :

Você e sua equipe de programadores foram contratados por pequena empresa para desenvolver o software de gerenciamento de funcionários. Este software deve ter o seguinte menu e opções:

```text
    1) Cadastrar Funcionário
    2) Consultar Funcionário
        1. Consultar Todos 
        2. Consultar por Id
        3. Consultar por setor
        4. Retornar ao menu
    3) Remover Funcionário
    4) Encerrar Programa
```
### Solução:

A solução para o presente problema está no pasta `Codes`. 

Arquivo: `empresa.py`

#### Imagens de Execução do Programa:

![Empresa 1](IMG/Empresa%201.png) 

![Empresa 2](IMG/Empresa%202.png)

![Empresa 3](IMG/Empresa%203.png)

![Empresa 4](IMG/Empresa%204.png)

![Empresa 5](IMG/Empresa%205.png)

![Empresa 6](IMG/Empresa%206.png)

![Empresa 7](IMG/Empresa%207.png)

---
## Guia Passo a Passo para Executar o Programa no Computador

### Pré-Requisitos:

- Computador com Windows ou Linux
- Acesso à internet (para download)
- Permissões de administrador/sudo

---

## Windows

### Passo 1: Download do Python

1. Acesse [python.org/downloads](https://www.python.org/downloads/)
2. Clique em "Download Python" (versão mais recente)
3. O instalador (.exe) será baixado automaticamente
   
### Passo 2: Instalação

1. Execute o arquivo baixado
2. **IMPORTANTE**: Marque a opção **"Add Python to PATH"** (na parte inferior)
3. Clique em "Install Now"
5. Aguarde a conclusão da instalação

### Passo 3: Verificar Instalação

1. Pressione `Win + R`, digite `cmd` e pressione Enter
2. No terminal, digite:
```bash
    python --version
```
3. irá aparecer a versão instalada (ex: Python 3.11.4)

### Passo 4: Executar Python

#### Opção A: Modo Interativo

```bash
python
  ou
python -i
```
#### Opção B: Executar arquivo .py

```bash
python nome_arquivo.py
```

#### Opção C: Usar IDE/Editor

- VS Code
- PyCharm
- IDLE (vem com a instalação)

## Linux 

### Passo 1: Verificar Python Existente

A maioria das distribuições já tem Python pré-instalado:

```bash
python3 --version
  ou
python --version
```

### Passo 2: Instalar/Atualizar (se necessário)

**Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install python3 python3-pip
```

**Fedora:**

```bash
sudo dnf install python3 python3-pip
```

**Arch Linux:**

```bash
sudo pacman -S python python-pip
```
### Passo 3: Executar Python

#### Opção A: Modo Interativo

```bash
python3
  ou
python
```
#### Opção B: Executar arquivo .py

```bash
python3 nome_arquivo.py
```

---
**Autor:** Wenderson Pereira Lopes 

**Curso:** Bacharelado em Engenharia de Software

**RU:** 3277863


*Trabalho Publicado: 06 de Julho de 2025*

*Lançado no GitHub: 05 de Janeiro de 2026*

>  **Importante:** Esse trabalho foi uma prática acadêmica com fins estritamete educacional pelo Instituição de Educação Superior do Grupo Uninter.


