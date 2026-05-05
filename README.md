# RunTray: Monitor de Desempenho Interativo

## Visão Geral

O RunTray é um aplicativo desktop leve e divertido que monitora o desempenho do sistema (CPU e RAM) em tempo real. Ele exibe animações interativas e personalizáveis na bandeja do sistema (System Tray) do Windows, oferecendo uma maneira visualmente rica e envolvente de acompanhar o uso de recursos do seu computador.

## Funcionalidades

*   **Monitoramento em Tempo Real:** Acompanhe o uso da CPU e da memória RAM com atualizações a cada segundo.
*   **Animações Dinâmicas:** Escolha entre diversas animações que reagem à carga da CPU, com velocidade e intensidade ajustadas dinamicamente.
*   **Bandeja do Sistema:** O aplicativo roda minimizado na bandeja do sistema, com um ícone animado.
*   **Tooltip Informativo:** Passe o mouse sobre o ícone para ver informações detalhadas de CPU e RAM.
*   **Menu de Contexto:** Acesse opções como trocar a animação, pausar o monitoramento e sair do aplicativo.
*   **Baixo Consumo de Recursos:** Desenvolvido para ser leve e otimizado, garantindo que o próprio monitor não sobrecarregue o sistema.

## Tecnologias Utilizadas

*   **Python:** Linguagem de programação principal.
*   **PyQt5:** Framework para a interface gráfica e integração com a bandeja do sistema.
*   **psutil:** Biblioteca para monitoramento de recursos do sistema.
*   **Pillow (PIL Fork):** Para manipulação de imagens e processamento de sprites.

## Instalação e Execução

Para instalar e executar o RunTray, siga os passos abaixo:

1.  **Clone o Repositório (ou baixe os arquivos):**

    ```bash
    git clone <URL_DO_REPOSITORIO>
    cd runtray
    ```

2.  **Crie e Ative um Ambiente Virtual (Recomendado):**

    ```bash
    python -m venv venv
    # No Windows
    .\venv\Scripts\activate
    # No macOS/Linux
    source venv/bin/activate
    ```

3.  **Instale as Dependências:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o Aplicativo:**

    ```bash
    python main.py
    ```

O aplicativo será iniciado e aparecerá como um ícone animado na bandeja do sistema.

## Estrutura do Projeto

```
runtray/
├── main.py             # Ponto de entrada do aplicativo
├── monitor.py          # Módulo para monitoramento de CPU e RAM
├── ui.py               # Lógica da interface gráfica e da bandeja do sistema
├── process_sprites.py  # Script para processar spritesheets em frames individuais
├── requirements.txt    # Dependências do projeto
└── animations/         # Pasta contendo os assets de animação
    ├── avatar/
    ├── burger/
    ├── cat/
    ├── dinosaur/
    ├── dragon/
    ├── fight/
    ├── horse/
    └── traffic_light/
```

## Sistema de Animações

O RunTray se destaca por suas diversas animações interativas. Cada animação é composta por uma sequência de sprites que mudam com base no uso da CPU. As animações disponíveis incluem:

*   **Cavalo Correndo:** Trota, corre normal, galopa intensamente.
*   **Gato Correndo:** Anda, corre leve, corre rápido.
*   **Dinossauro:** Parado/andando devagar, caminhando, correndo/destruindo.
*   **Dragão:** Dormindo, acordado, soltando fogo.
*   **Hambúrguer:** Inteiro, metade, quase vazio, vazio (representando consumo).
*   **Semáforo:** Verde, Amarelo, Vermelho (com brilho).
*   **Avatar IA:** Calmo, Atento, Estressado (com cores e efeitos visuais).
*   **Personagem Lutando contra o "Lag":** Vitória, Equilíbrio, Derrota.

As animações são controladas pela porcentagem de uso da CPU, com a velocidade de transição entre os frames também sendo ajustada dinamicamente para refletir a intensidade do uso.

## Geração de Sprites (Prompts de IA)

Os sprites para as animações foram gerados utilizando inteligência artificial, com foco em um estilo "flat design moderno" com cores vibrantes e fundos transparentes. Abaixo estão os prompts utilizados para cada conjunto de sprites:

### Cavalo

```
A sprite sheet of a horse running, 6 frames of animation, side view, modern flat design, vibrant yet soft colors, minimalist vector art, 2D game sprite style, white background.
```

### Gato

```
A sprite sheet of a cute cat running, 6 frames of animation, side view, modern flat design, vibrant yet soft colors, minimalist vector art, 2D game sprite style, white background.
```

### Dinossauro

```
A sprite sheet of a cute dinosaur, including idle, walking, and running frames, 8 frames total, side view, modern flat design, vibrant yet soft colors, minimalist vector art, 2D game sprite style, white background.
```

### Dragão

```
A sprite sheet of a cute dragon, including sleeping, idle, and breathing fire states, 8 frames total, side view, modern flat design, vibrant yet soft colors, minimalist vector art, 2D game sprite style, white background.
```

### Hambúrguer

```
A sprite sheet showing a delicious hamburger being eaten in 4 stages: whole, half-eaten, almost gone, and just crumbs. Modern flat design, vibrant colors, minimalist vector art, white background.
```

### Semáforo

```
A sprite sheet of a traffic light with three states: Green, Yellow, and Red. Modern flat design, glowing effect for the active light, minimalist vector art, white background.
```

### Avatar IA

```
A sprite sheet of a futuristic AI avatar head with three emotional states: Calm (blue/green), Attentive (yellow), and Stressed (red/glitchy). Modern flat design, holographic aesthetic, minimalist vector art, white background.
```

### Personagem Lutando contra o "Lag"

```
A sprite sheet of a small heroic character fighting a giant pixelated 'LAG' monster. Three states: Victory (hero standing over monster), Equilibrium (hero and monster clashing), and Defeat (hero being pushed back). Modern flat design, vibrant colors, minimalist vector art, white background.
```

## Contribuição

Sinta-se à vontade para contribuir com novas animações, melhorias de código ou correções de bugs. Consulte as [diretrizes de contribuição](CONTRIBUTING.md) para mais detalhes. (Ainda não implementado)

## Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes. (Ainda não implementado)
