# Atividade Trainee EDROM - Pacote ROS2 "Calculator"

Este repositório contém a solução para a Atividade 2, focada nos conceitos de Serviços e Clientes (Services/Clients) em ROS2.

O projeto foi desenvolvido por **Kauan Machado**.

## 🎯 Objetivo do Projeto

O objetivo desta atividade é construir um sistema de comunicação síncrona, com requisição e resposta, em ROS2.

O sistema é composto por dois nós:
**`servidor`**: Um nó que oferece um serviço chamado `/add_two_ints`. Ele aguarda por um pedido contendo dois números inteiros e retorna a soma deles como resposta.
**`cliente`**: Um nó que chama o serviço `/add_two_ints`, enviando dois números inteiros e aguardando a resposta do servidor para imprimi-la.

## ⚙️ Como Compilar e Executar

Siga os passos abaixo a partir da raiz do seu workspace do ROS2.

### 1. Compilar o Pacote
Com o pacote já dentro da pasta `src` do seu workspace, navegue até a raiz do workspace e execute o comando de compilação do `colcon`:

```bash
colcon build
```

### 2. Carregar o Ambiente
Após a compilação, abra dois terminais para executar os nós. É necessário carregar o ambiente do workspace em ambos para que o ROS2 encontre o pacote:

```bash
source install/setup.bash
```

### 3. Executar os Nós

* **No Terminal 1**, execute o nó `servidor`:

    ```bash
    ros2 run calculator servidor
    ```

* **No Terminal 2**, execute o nó `cliente`, passando os dois números a serem somados como argumentos:

    ```bash
    ros2 run calculator cliente 35 7
    ```

O terminal do cliente exibirá o resultado da soma.