# Atividade Prática – Unidade 1 (Conjuntos em python)

## Autores:  
Tereza Clarice da Silva Rocha  
Virgínia Maria Môndego Ferreira

## Sobre

Este projeto consiste em um programa desenvolvido em Python para a disciplina de Lógica e Matemática Discreta, ministrada pelo profº. Rondineli Seba, pela Universidade Federal do Maranhão.
O objetivo é aplicar conceitos fundamentais da Teoria dos Conjuntos através da manipulação de dados.
O programa trabalha com um Conjunto Universo (U) pré-definido de nomes de frutas. A partir dele:
- Solicita ao usuário um Conjunto $A$ (validando se os elementos pertencem a $U$ e se a quantidade está entre 4 e 8).
- Gera automaticamente um Conjunto $B$ (aleatório, também subconjunto de $U$).
- Calcula e exibe as operações de conjuntos, cardinalidades e complementos.

## Estrutura do repositório:  
A entrega deste projeto segue a estrutura de arquivos solicitada, contendo:

- main.py: Código fonte principal contendo toda a lógica do programa, validações e funções.

- README.md: Este arquivo de documentação com as instruções e explicações teóricas.

## Como executar o código:
- O código utiliza apenas bibliotecas padrão do Python, não sendo necessária nenhuma instalação externa a mais, fora o Python 3.x
- Biblioteca random (nativa)
- Comando de execução: abra o terminal na pasta onde o arquivo foi salvo e execute:
  ```
  python main.py
  ```
## Descrição das funções do programa:  
O código foi modularizado em funções para garantir boas práticas, organização e facilidade de leitura:

- texto_para_conjunto(entrada): Função utilitária que recebe uma string (ex: "uva, caju"), separa por vírgulas, remove espaços, converte para minúsculas e retorna um objeto do tipo set.

- ler_conjunto_A(): Gerencia a interação com o usuário. Possui um loop de validação que garante que o tamanho do conjunto esteja entre 4 e 8 elementos e que todas as frutas digitadas pertençam ao Conjunto Universo ($U$). Caso contrário, solicita nova entrada.

- gerar_conjunto_B(): Utiliza random.sample para selecionar aleatoriamente entre 4 e 8 frutas do Conjunto Universo, garantindo que $B \subset U$.

- mostrar_resultados(A, B): O núcleo lógico do programa. Recebe os dois conjuntos validados, realiza as operações matemáticas (união, interseção, etc.) e imprime os resultados formatados no console.

- main(): Função principal que orquestra a execução do programa.


### Relação com a Teoria dos Conjuntos:  
O programa utiliza a estrutura de dados nativa set do Python, que implementa fielmente as definições matemáticas de conjuntos (elementos não ordenados e sem duplicatas). 
Veja como os conceitos foram aplicados:
1. Pertinência e subconjuntos: todo conjunto criado ($A$ e $B$) é, por definição do código, um subconjunto do Universo ($U$). A validação A - U garante que não existam elementos em $A$ que não pertençam a $U$.
2. Operações fundamentais: as operações foram traduzidas para os operadores de conjuntos do Python: União ($A \cup B$): Elementos que estão em A ou em B. (Código: A | B); Interseção ($A \cap B$): Elementos que estão em A e em B simultaneamente. (Código: A & B); Diferença ($A - B$): Elementos que pertencem a A, mas não a B. (Código: A - B); Diferença Simétrica ($A \Delta B$): Elementos que pertencem a apenas um dos conjuntos. (Código: A ^ B)
3. Cardinalidade: o conceito de cardinalidade (número de elementos de um conjunto, denotado por $|A|$) é obtido através da função len(). O programa exibe $|A|$, $|B|$ e $|A \cup B|$.
4. Complemento: como existe um conjunto universo ($U$) bem definido, o programa calcula o complemento de um conjunto $A$ (denotado por $A^c$ ou $\bar{A}$), que são todos os elementos de $U$ que não estão em $A$, sendo U - A.


