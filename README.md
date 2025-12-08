# Sistema de Adoção de Animais  

## Manual de Uso e Documentação do Código

---

## 📌 Introdução

Este repositório contém um sistema em Python para gerenciamento de animais em um abrigo.  
O sistema permite:

- Cadastrar animais  
- Listar animais  
- Atualizar informações  
- Remover animais  
- Adicionar tarefas com datas  
- Armazenar todos os dados em um arquivo local (`animais.txt`)

Este README serve como manual completo para compreender o funcionamento do programa.

---

## 📂 Estrutura de Armazenamento

Os dados são salvos no arquivo:

Cada animal possui as seguintes informações:

- **ID** — Código único gerado automaticamente  
- **NOME** — Nome do animal  
- **ESPÉCIE** — Espécie (ex.: cachorro, gato)  
- **RAÇA** — Raça do animal  
- **IDADE** — Idade em anos  
- **SAÚDE** — Estado de saúde  
- **DATA_CHEGADA** — No formato `AAAA-MM-DD`  
- **COMPORTAMENTO** — Descrição comportamental  
- **TAREFAS** — Lista no formato `Descrição DATA`

Cada registro é separado por:

---

## 🧠 Explicação das Funções

### 🔹 `gerar_id(animais)`

Gera um número aleatório de 6 dígitos e garante que não exista outro igual na lista.

---

### 🔹 `salvar_animais(animais)`

Salva toda a lista de animais no arquivo `animais.txt`, sobrescrevendo o conteúdo anterior.

---

### 🔹 `carregar_animais()`

Lê o arquivo e reconstrói a lista de animais em formato de dicionários.

---

### 🔹 `adicionar_animal()`

Solicita ao usuário os dados do novo animal, gera ID automaticamente e registra no arquivo.

---

### 🔹 `listar_animais()`

Mostra todos os animais cadastrados com seus dados e tarefas.  
Também calcula:

- Quantos dias faltam para cada tarefa  
- Se ela é hoje  
- Ou se está atrasada  

---

### 🔹 `buscar_animal_por_id(animais, id_busca)`

Retorna o dicionário do animal correspondente ao ID informado.

---

### 🔹 `atualizar_animal()`

Edita os dados de um animal já existente.  
Campos deixados em branco são mantidos.

---

### 🔹 `remover_animal()`

Remove um animal do arquivo com base no ID informado.

---

### 🔹 `adicionar_tarefa()`

Adiciona uma nova tarefa ao animal

---

### 🔹 `extrair_data(texto)`

Procura automaticamente por datas no formato `AAAA-MM-DD` dentro do texto das tarefas.

---

### 🔹 `menu()`

Exibe o menu principal do sistema e chama as funções conforme a escolha do usuário.

---

## ▶️ Fluxo do Sistema

1. O programa inicia exibindo o menu principal.  
2. O usuário escolhe uma das opções:  
   - Adicionar animal  
   - Listar animais  
   - Atualizar animal  
   - Remover animal  
   - Adicionar tarefa  
3. O sistema executa a ação solicitada.  
4. O menu é exibido novamente até o usuário escolher **Sair**.

---

## ⚠️ Observações Importantes

- O arquivo `animais.txt` deve estar na mesma pasta do programa.  
- Datas devem seguir o formato `AAAA-MM-DD`.  
- Tarefas precisam conter uma data válida para cálculos funcionarem.  
- O programa é totalmente baseado em entrada pelo terminal.

---

## ✅ Conclusão

Este sistema foi desenvolvido para ser prático, funcional e fácil de manter.  
O README pode ser usado como documentação oficial do projeto.

Se quiser gerar automaticamente este README como arquivo, ou convertê-lo em PDF, é só pedir!
