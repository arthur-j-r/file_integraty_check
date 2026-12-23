# File Integrity Checker

Verificador de integridade de arquivos desenvolvido em Python. O programa utiliza o algoritmo SHA-256 para registrar a assinatura digital de um arquivo e identificar alterações em seu conteúdo.

## Funcionalidades

- Cálculo de hashes SHA-256 de arquivos locais.
- Armazenamento dos hashes em um arquivo JSON.
- Verificação individual da integridade de cada arquivo cadastrado.
- Identificação de arquivos não cadastrados, íntegros ou modificados.
- Proteção contra sobrescrita do hash original pelo modo `write`.
- Criação automática do arquivo de registros quando ele não existe.

## Requisitos

- Python 3 (desenvolvido com Python 3.11).
- Nenhuma biblioteca externa: o projeto utiliza `hashlib`, `json` e `sys`, disponíveis na biblioteca padrão do Python.

## Como utilizar

Coloque o arquivo `main.py` no diretório do projeto e execute os comandos abaixo no terminal.

### Cadastrar um arquivo

```bash
python main.py documento.txt write
```

O programa calcula o hash SHA-256 do arquivo e o registra em `hashes.json`, caso o caminho ainda não esteja cadastrado.

### Verificar a integridade

```bash
python main.py documento.txt show
```

Possíveis resultados:

| Estado | Significado |
|---|---|
| Hash não encontrado | O arquivo ainda não possui um registro de referência. |
| Integridade confirmada | O hash atual corresponde ao hash original. |
| Integridade comprometida | O conteúdo atual é diferente daquele registrado inicialmente. |

Caso um arquivo cadastrado seja modificado, o modo `write` não substitui o hash original.

## Estrutura do projeto

```text
file-integrity-checker/
├── main.py
├── hashes.json  # Gerado automaticamente durante o uso
└── README.md
```

O arquivo `hashes.json` associa cada caminho de arquivo ao respectivo hash SHA-256 de referência. Recomenda-se manter os registros em uma localização protegida e não publicar dados de arquivos pessoais no repositório.

## Conceitos praticados

- Integridade da informação e funções criptográficas de hash.
- Manipulação de arquivos binários.
- Persistência de dados com JSON.
- Dicionários e funções em Python.
- Interface de linha de comando (CLI).
- Tratamento de exceções e separação de responsabilidades.

## Limitações da versão atual

- Os arquivos são carregados integralmente na memória antes do cálculo do hash.
- Caminhos relativos e absolutos podem gerar registros distintos para o mesmo arquivo.
- A referência armazenada depende da proteção do próprio arquivo `hashes.json`: o SHA-256, por si só, não impede que alguém altere o registro.
- O programa detecta diferenças de conteúdo, mas não identifica quem realizou a alteração nem quando ela ocorreu.

## Melhorias futuras

- [ ] Processar arquivos em blocos para reduzir o consumo de memória.
- [ ] Normalizar os caminhos dos arquivos.
- [ ] Reforçar a proteção dos registros de referência e o tratamento de JSON inválido.
- [ ] Adicionar testes automatizados.
- [ ] Implementar um modo separado de atualização intencional dos hashes.

## Objetivo educacional

Projeto desenvolvido como parte de uma trilha prática de estudos em Python e cibersegurança, com foco na implementação de soluções próprias e em boas práticas de desenvolvimento. Destinado à verificação de arquivos próprios ou autorizados.
