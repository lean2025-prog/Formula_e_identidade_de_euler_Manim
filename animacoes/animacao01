from manim import *
class eixos(Scene):
    def construct(self):
        # Cria o plano complexo
        eixo = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=7,
            y_length=7,
            axis_config={'color': WHITE, 'include_ticks': False},
            tips=True
        )
        # Cria os rótulos dos eixos
        labels = eixo.get_axis_labels(x_label='Re(z)', y_label='Im(z)')
        labels[1].next_to(eixo.y_axis, LEFT, buff=0.1)
        labels[1].shift(UP * 2.7)
        labels[0].next_to(eixo.x_axis, DOWN, buff=0.1)
        labels[0].shift(RIGHT * 2.7)
        # Cria o ponto que representa z = 2 + i
        ponto = Dot(eixo.c2p(2, 1), color=YELLOW)
        # Cria o vetor da origem até o ponto (2, 1)
        vetor = Arrow(
            eixo.c2p(0, 0),
            eixo.c2p(2, 1),
            buff=0,
            color=YELLOW
        )
        # Escreve o número complexo ao lado do ponto
        numero = MathTex(
            "z = 2 + i",
            color=YELLOW,
            font_size=55
        ).scale(0.7)
        numero.next_to(ponto, UR, buff=0.10)
        # Cria o título do exemplo
        titulo_exemplo = VGroup(
            Text("Exemplo:", font_size=22),
            MathTex("2+i", font_size=30)
        ).arrange(RIGHT, buff=0.12)
        # Indica a parte real
        parte_real = MathTex(
            r"\text{Parte real: } 2",
            font_size=25
        )
        # Indica a parte imaginária
        parte_imaginaria = MathTex(
            r"\text{Parte imaginária: } 1",
            font_size=25
        )
        informacoes = VGroup(
            parte_real,
            parte_imaginaria
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        bloco_informativo = VGroup(
            titulo_exemplo,
            informacoes
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        bloco_informativo.to_corner(UR, buff=0.4)
        bloco_informativo.shift(DOWN * 0.7)
        
        title1 = Text(
            "Representação geométrica de um número complexo",
            font_size=30,
            color=YELLOW
        ).next_to(eixo, UP, buff=0.5)
        
        titulo_representacao = VGroup(
    Text("Representação geométrica de", font_size=21, color=YELLOW),
    Text("um número complexo", font_size=23, color=YELLOW)
).arrange(
    DOWN,
    aligned_edge=LEFT,
    buff=0.12
).move_to([-4.7, 3.0, 0])
        circunferencia = Circle(color=BLUE)
        circunferencia.scale(eixo.x_axis.unit_size * 1.3)
        circunferencia.move_to(eixo.c2p(0, 0))
        # Define o ângulo inicial: 45 graus
        angulo = PI / 4
        # Calcula as coordenadas do ponto na circunferência
        x = np.cos(angulo)
        y = np.sin(angulo)
        # Cria o ponto sobre a circunferência
        ponto_unitario = Dot(
            eixo.c2p(x, y),
            color=YELLOW
        )
        # Cria o vetor unitário
        vetor_unitario = Arrow(
            eixo.c2p(0, 0),
            eixo.c2p(x, y),
            buff=0,
            color=YELLOW
        )
        ponto_unitario.move_to(
    eixo.c2p(1.3 * x, 1.3 * y)
)

        vetor_unitario.put_start_and_end_on(
        eixo.c2p(0, 0),
        eixo.c2p(1.3 * x, 1.3 * y)
)
        # ------------------------------------------
        # ETAPA 1: REPRESENTAÇÃO DO NÚMERO COMPLEXO
        # ------------------------------------------
        self.play(Write(title1), run_time=2)
        self.play(FadeIn(titulo_representacao))
        self.play(Create(eixo), Write(labels), run_time=2)
        self.play(FadeIn(ponto))
        self.play(GrowArrow(vetor))
        self.play(Write(numero))
        self.play(Write(bloco_informativo))
        self.wait(2)
        # ------------------------------------------
        # ETAPA 2: CIRCUNFERÊNCIA UNITÁRIA
        # ------------------------------------------
        self.play(
            FadeOut(ponto),
            FadeOut(vetor),
            FadeOut(numero),
            FadeOut(bloco_informativo)
        )
        titulo_circunferencia = Text(
    "A circunferência unitária",
    font_size=26,
    color=YELLOW
).move_to([4.4, 3.2, 0])
        self.play(
    FadeOut(title1),
    FadeIn(titulo_circunferencia)
)

        self.play(
    Create(circunferencia),
    FadeOut(titulo_representacao)
)
        self.play(FadeIn(ponto_unitario))
        self.play(GrowArrow(vetor_unitario))
        self.wait(2)
        # ------------------------------------------
        # ETAPA 3: DESLOCAMENTO PARA A ESQUERDA
        # ------------------------------------------
        desenho = VGroup(
            eixo,
            labels,
            circunferencia,
            ponto_unitario,
            vetor_unitario
        )
        self.play(
            desenho.animate.shift(LEFT * 2.2),
            run_time=1.5
        )
        # ------------------------------------------
        # ETAPA 4: EXPLICAÇÃO DA CIRCUNFERÊNCIA
        # ------------------------------------------
        titulo_explicacao = Text(
            "O que é?",
            font_size=25
        )
        explicacao1 = Text(
            "É uma circunferência com",
            font_size=18
        )
        explicacao2 = Text(
            "centro na origem e raio 1.",
            font_size=18
        )
        explicacao3 = Text(
            "Todo ponto (x, y) sobre ela",
            font_size=18
        )
        explicacao4 = Text(
            "satisfaz a seguinte relação:",
            font_size=18
        )
        equacao = MathTex(
            r"x^2+y^2=1",
            font_size=34
        )
        bloco_explicacao = VGroup(
            titulo_explicacao,
            explicacao1,
            explicacao2,
            explicacao3,
            explicacao4,
            equacao
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.2
        )
        bloco_explicacao.to_edge(RIGHT, buff=0.35)
        bloco_explicacao.shift(LEFT * 0.5)
        self.play(Write(titulo_explicacao))
        self.play(
            FadeIn(explicacao1),
            FadeIn(explicacao2)
        )
        self.play(
            FadeIn(explicacao3),
            FadeIn(explicacao4)
        )
        self.play(Write(equacao))
        self.wait(3)
        # ------------------------------------------
        # ETAPA 5: INTRODUÇÃO DO ÂNGULO
        # ------------------------------------------
        self.play(FadeOut(bloco_explicacao))
        titulo_angulo = Text(
    "O ângulo na circunferência unitária",
    font_size=23,
    color=YELLOW
).move_to([3.5, 3.2, 0])
        self.play(
            FadeOut(titulo_circunferencia),
            FadeIn(titulo_angulo)
        )
        # Obtém a origem após o deslocamento do plano
        origem = eixo.c2p(0, 0)
        # Cria o arco entre o eixo real positivo e o vetor
        arco_angulo = Arc(
            radius=0.45 * eixo.x_axis.unit_size,
            start_angle=0,
            angle=angulo,
            arc_center=origem,
            color=GREEN,
            stroke_width=5
        )
        # Rótulo do ângulo
        rotulo_angulo = MathTex(
            r"\theta",
            font_size=28,
            color=GREEN
        )
        rotulo_angulo.move_to(
            origem + RIGHT * 0.48 + UP * 0.20
        )
        self.play(Create(arco_angulo), run_time=1.5)
        self.play(Write(rotulo_angulo))
        # ------------------------------------------
        # ETAPA 6: EXPLICAÇÃO DO ÂNGULO
        # ------------------------------------------
        titulo_texto_angulo = VGroup(
            Text("O ângulo", font_size=25, color=YELLOW),
            MathTex(r"\theta", font_size=29, color=GREEN)
        ).arrange(RIGHT, buff=0.12)
        frase1 = VGroup(
            Text("O ângulo", font_size=18),
            MathTex(r"\theta", font_size=21, color=GREEN),
            Text("determina a", font_size=18)
        ).arrange(RIGHT, buff=0.06)
        frase2 = Text(
            "posição do ponto na",
            font_size=18
        )
        frase3 = Text(
            "circunferência.",
            font_size=18
        )
        frase4 = Text(
            "Quando ele varia, o ponto",
            font_size=18
        )
        frase5 = Text(
            "percorre a circunferência.",
            font_size=18
        )
        bloco_texto_angulo = VGroup(
            titulo_texto_angulo,
            frase1,
            frase2,
            frase3,
            frase4,
            frase5
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.2
        )
        bloco_texto_angulo.to_edge(RIGHT, buff=0.25)
        bloco_texto_angulo.shift(LEFT * 0.15)
        self.play(Write(titulo_texto_angulo))
        self.play(
            FadeIn(frase1),
            FadeIn(frase2),
            FadeIn(frase3)
        )
        self.play(
            FadeIn(frase4),
            FadeIn(frase5)
        )
        self.wait(4)
        # Retira o texto explicativo
        self.play(FadeOut(bloco_texto_angulo))
        # ------------------------------------------
        # ETAPA 7: ZOOM E SENO E COSSENO
        # ------------------------------------------
        titulo_coordenadas = Text(
    "As coordenadas na circunferência unitária",
    font_size=21,
    color=YELLOW
).move_to([3.5, 3.2, 0])
        self.play(
            FadeOut(titulo_angulo),
            FadeIn(titulo_coordenadas)
        )
        # Agrupa o desenho, o arco e o ângulo
        diagrama = VGroup(
            desenho,
            arco_angulo,
            rotulo_angulo
        )
        # Amplia o diagrama em torno da origem e desloca
        # um pouco mais para a esquerda, liberando espaço
        # para os rótulos e a explicação
        self.play(
    diagrama.animate.scale(
        1.4,
        about_point=origem
    ).shift(LEFT * 0.5),
    run_time=1.5
)

        
        # Atualiza as posições usando o plano já ampliado
        posicao_ponto = eixo.c2p(1.3 * x, 1.3 * y)
        posicao_x = eixo.c2p(1.3 * x, 0)
        posicao_y = eixo.c2p(0, 1.3 * y)

        # Projeções do ponto nos eixos
        projecao_vertical = DashedLine(
            posicao_ponto,
            posicao_x,
            color=BLUE,
            stroke_width=3
        )
        projecao_horizontal = DashedLine(
            posicao_ponto,
            posicao_y,
            color=BLUE,
            stroke_width=3
        )

        # Marca as projeções nos eixos
        ponto_x = Dot(posicao_x, color=BLUE, radius=0.06)
        ponto_y = Dot(posicao_y, color=BLUE, radius=0.06)

        # Rótulo do cosseno, junto à projeção horizontal
        rotulo_cosseno = MathTex(
            r"\cos\theta",
            font_size=30,
            color=WHITE
        ).next_to(ponto_x, DOWN, buff=0.15)

        # Rótulo do seno, junto à projeção vertical
        rotulo_seno = MathTex(
            r"\sin\theta",
            font_size=30,
            color=WHITE
        ).next_to(ponto_y, LEFT, buff=0.15)

        
        # Desenha as projeções
        self.play(
            Create(projecao_vertical),
            Create(projecao_horizontal)
        )
        self.play(
            FadeIn(ponto_x),
            FadeIn(ponto_y)
        )
        self.play(
            Write(rotulo_cosseno),
            Write(rotulo_seno)
        )
        # ------------------------------------------
        # ETAPA 8: EXPLICAÇÃO DO SENO E COSSENO
        # ------------------------------------------
        titulo_trigonometria = Text(
            "As coordenadas do ponto",
            font_size=23,
            color=YELLOW
        )
        texto_coord1 = Text(
            "Na circunferência unitária,",
            font_size=17
        )
        texto_coord2 = Text(
            "as coordenadas do ponto são",
            font_size=17
        )
        formula_coordenadas = MathTex(
            r"P=(\cos\theta,\sin\theta)",
            font_size=27
        )
        texto_coord3 = Text(
            "O cosseno corresponde à",
            font_size=17
        )
        texto_coord4 = Text(
            "coordenada horizontal.",
            font_size=17
        )
        texto_coord5 = Text(
            "O seno corresponde à",
            font_size=17
        )
        texto_coord6 = Text(
            "coordenada vertical.",
            font_size=17
        )
        # Agrupa apenas os textos explicativos e a fórmula
        bloco_coordenadas = VGroup(
            texto_coord1,
            texto_coord2,
            formula_coordenadas,
            texto_coord3,
            texto_coord4,
            texto_coord5,
            texto_coord6
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.18
)

        # Posiciona o bloco à direita do plano
        bloco_coordenadas.to_edge(RIGHT, buff=0.25)
        bloco_coordenadas.shift(LEFT * 0.40)

        # Coloca o título acima do bloco, alinhado à esquerda
        titulo_trigonometria.next_to(
            bloco_coordenadas,
            UP,
            aligned_edge=LEFT,
            buff=0.25
)
        self.play(
    Write(titulo_trigonometria),
    FadeOut(titulo_coordenadas),
    run_time=1.2
)
        self.play(
            FadeIn(texto_coord1),
            FadeIn(texto_coord2)
        )
        self.play(Write(formula_coordenadas))
        self.play(
            FadeIn(texto_coord3),
            FadeIn(texto_coord4)
        )
        self.play(
            FadeIn(texto_coord5),
            FadeIn(texto_coord6)
        )
        self.wait(5)
        # ------------------------------------------
        # ETAPA 9: INTRODUÇÃO À FÓRMULA DE EULER
        # ------------------------------------------

        # Retira as projeções e as informações da etapa anterior.
        # Mantém o plano, a circunferência, o ponto e o vetor.
        self.play(
            FadeOut(projecao_vertical),
            FadeOut(projecao_horizontal),
            FadeOut(ponto_x),
            FadeOut(ponto_y),
            FadeOut(rotulo_cosseno),
            FadeOut(rotulo_seno),
            FadeOut(bloco_coordenadas),
            FadeOut(titulo_trigonometria)
        )

        # Atualiza o título da etapa
        titulo_euler = Text(
    "A fórmula de Euler",
    font_size=26,
    color=YELLOW
).move_to([4.6, 3.2, 0])

        self.play(
    FadeIn(titulo_euler)
)

        # Apresenta o texto e a expressão do número complexo
        texto_numero_complexo = Text(
            "O número complexo associado ao ponto é:",
            font_size=17
        )

        formula_numero_complexo = MathTex(
            r"z=\cos\theta+i\sin\theta",
            font_size=30
        )

        bloco_numero_complexo = VGroup(
            texto_numero_complexo,
            formula_numero_complexo
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.25
        )

        bloco_numero_complexo.to_edge(RIGHT, buff=0.05)
        bloco_numero_complexo.shift(LEFT * 0.15 + UP * 1)

        self.play(Write(texto_numero_complexo))
        self.play(Write(formula_numero_complexo))
        self.wait(2)

        # Apresenta a fórmula de Euler, preservando o texto original
        texto_euler = Text(
            "Pela fórmula de Euler:",
            font_size=20
        )

        formula_euler = MathTex(
            r"e^{i\theta}=\cos\theta+i\sin\theta",
            font_size=25
        )

                # Agrupa o texto e a fórmula
        bloco_euler = VGroup(
            texto_euler,
            formula_euler
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.25
        )

        # Posiciona o conjunto à direita, sem ultrapassar a tela
        bloco_euler.move_to([4.0, 0.8, 0])

        self.play(
            FadeOut(bloco_numero_complexo),
            run_time=0.8
        )
        self.play(Write(texto_euler))
        self.play(Write(formula_euler), run_time=2)
        self.wait(2)

        # Destaca o vetor e identifica o número complexo no plano
        rotulo_vetor_euler = MathTex(
            r"z=e^{i\theta}",
            font_size=27,
            color=YELLOW
        )
        rotulo_vetor_euler.next_to(
            ponto_unitario,
            UR,
            buff=0.15
        )

        self.play(
            Indicate(vetor_unitario, color=YELLOW),
            FadeIn(rotulo_vetor_euler),
            run_time=1.5
        )
        self.wait(3)

        # ------------------------------------------
        # ETAPA 10: ROTAÇÃO E VALORES DO NÚMERO COMPLEXO
        # ------------------------------------------
        # Nesta etapa, o ângulo varia continuamente de 0° a 360°.
        # O ponto, o vetor e os valores de cos(θ) e sen(θ) são atualizados.

        titulo_rotacao = Text(
    "Como o número complexo varia?",
    font_size=20,
    color=YELLOW
).move_to([4.4, 3.2, 0])

        # Retira a fórmula anterior e o desenho estático do ponto e do vetor.
        self.play(
            FadeOut(titulo_euler),
            FadeIn(titulo_rotacao),
            FadeOut(bloco_euler),
            FadeOut(ponto_unitario),
            FadeOut(vetor_unitario),
            FadeOut(arco_angulo),
            FadeOut(rotulo_angulo),
            FadeOut(rotulo_vetor_euler),
            run_time=1
        )

        # Controla o ângulo da animação, em radianos.
        theta_tracker = ValueTracker(0)

        # A origem do plano já considera o deslocamento e o zoom anteriores.
        origem_rotacao = eixo.c2p(0, 0)

        # O ponto e o vetor acompanham o ângulo em tempo real.
        ponto_movimento = always_redraw(
            lambda: Dot(
                eixo.c2p(
                    1.3 * np.cos(theta_tracker.get_value()),
                    1.3 * np.sin(theta_tracker.get_value())
                ),
                color=YELLOW,
                radius=0.10
            )
        )

        vetor_movimento = always_redraw(
            lambda: Arrow(
                origem_rotacao,
                eixo.c2p(
                    1.3 * np.cos(theta_tracker.get_value()),
                    1.3 * np.sin(theta_tracker.get_value())
                ),
                buff=0,
                color=YELLOW,
                stroke_width=5,
                max_tip_length_to_length_ratio=0.15
            )
        )
         # Rótulo que acompanha o ponto durante a rotação.
        
        # Rótulo que acompanha o ponto, sempre pelo lado de fora.
        rotulo_movimento = always_redraw(
            lambda: MathTex(
                r"e^{i\theta}",
                font_size=36,
                color=YELLOW
            ).next_to(
                eixo.c2p(
                    1.3 * np.cos(theta_tracker.get_value()),
                    1.3 * np.sin(theta_tracker.get_value())
                ),
                1.3 * np.array([
                    np.cos(theta_tracker.get_value()),
                    np.sin(theta_tracker.get_value()),
                    0
                ]),
                buff=0.15
            )
        )


        # O arco verde indica o ângulo atual, contado a partir do eixo real positivo.
        arco_movimento = always_redraw(
            lambda: Arc(
                radius=0.34 * eixo.x_axis.unit_size,
                start_angle=0,
                angle=max(theta_tracker.get_value(), 0.001),
                arc_center=origem_rotacao,
                color=GREEN,
                stroke_width=4
            )
        )

        self.add(
        arco_movimento,
        vetor_movimento,
        ponto_movimento,
        rotulo_movimento
        )

        # Painel lateral: a expressão simbólica e os valores numéricos atualizados.
        formula_dinamica = MathTex(
            r"z=\cos\theta+i\sin\theta",
            font_size=25
        ).move_to([4.15, 2.05, 0])

        valor_angulo = always_redraw(
            lambda: VGroup(
                Text("Ângulo (graus):", font_size=19),
                DecimalNumber(
                    theta_tracker.get_value() * 180 / PI,
                    num_decimal_places=0,
                    font_size=22,
                    color=GREEN
                )
            ).arrange(RIGHT, buff=0.12).move_to([4.15, 1.25, 0])
        )

        valor_real = always_redraw(
            lambda: VGroup(
                Text("Parte real:", font_size=19),
                DecimalNumber(
                    np.cos(theta_tracker.get_value()),
                    num_decimal_places=2,
                    font_size=22,
                    color=BLUE
                )
            ).arrange(RIGHT, buff=0.12).move_to([4.15, 0.45, 0])
        )

        valor_imaginario = always_redraw(
            lambda: VGroup(
                Text("Parte imaginária:", font_size=19),
                DecimalNumber(
                    np.sin(theta_tracker.get_value()),
                    num_decimal_places=2,
                    font_size=22,
                    color=BLUE
                )
            ).arrange(RIGHT, buff=0.12).move_to([4.15, -0.35, 0])
        )

        valor_complexo = always_redraw(
            lambda: VGroup(
                MathTex("z=", font_size=25, color=YELLOW),
                DecimalNumber(
                    np.cos(theta_tracker.get_value()),
                    num_decimal_places=2,
                    font_size=25,
                    color=YELLOW
                ),
                MathTex("+", font_size=25, color=YELLOW),
                DecimalNumber(
                    np.sin(theta_tracker.get_value()),
                    num_decimal_places=2,
                    font_size=25,
                    color=YELLOW
                ),
                MathTex("i", font_size=25, color=YELLOW)
            ).arrange(RIGHT, buff=0.07).move_to([4.15, -1.35, 0])
        )

        self.play(
            Write(formula_dinamica),
            FadeIn(valor_angulo),
            FadeIn(valor_real),
            FadeIn(valor_imaginario),
            FadeIn(valor_complexo),
            run_time=1.5
        )

        # O ângulo percorre a circunferência completa em sentido anti-horário.
        self.play(
            theta_tracker.animate.set_value(TAU),
            run_time=14,
            rate_func=linear
        )

        self.wait(4)
        
        
        # ------------------------------------------
        # ETAPA 11: IDENTIDADE DE EULER
        # ------------------------------------------

        # Leva o ponto até θ = π, no eixo real negativo.
        self.play(
            theta_tracker.animate.set_value(PI),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)

        # Amplia o plano para destacar o ponto (-1, 0).
        # O ponto, o vetor e o arco são dinâmicos e acompanham theta_tracker.
        self.play(
            eixo.animate.scale(
                1.25,
                about_point=origem_rotacao
            ),
            labels.animate.scale(
                1.25,
                about_point=origem_rotacao
            ),
            circunferencia.animate.scale(
                1.25,
                about_point=origem_rotacao
            ),
            run_time=1.5
        )

        # Retira o painel de valores e o título da rotação.
        self.play(
            FadeOut(valor_angulo),
            FadeOut(valor_real),
            FadeOut(valor_imaginario),
            FadeOut(valor_complexo),
            FadeOut(formula_dinamica),
            FadeOut(arco_movimento),
            FadeOut(rotulo_movimento),
            FadeOut(titulo_rotacao),
            run_time=1.2
        )

        # Identifica o ponto correspondente a e^(iπ) = (-1, 0).
        rotulo_identidade_ponto = MathTex(
            r"e^{i\pi}=(-1,0)",
            font_size=26,
            color=YELLOW
        ).next_to(
            ponto_movimento,
            UP,
            buff=0.20
            ).shift(LEFT * 1.1 + DOWN * 0.15)

        # Nome acima da expressão, próximo ao ponto.
        texto_identidade_ponto = Text(
            "Identidade de Euler",
            font_size=18,
            color=YELLOW
        ).next_to(
            rotulo_identidade_ponto,
            UP,
            buff=0.08
        )

        # Indica que o vetor tem módulo igual a 1.
        rotulo_raio = MathTex(
            r"r=1",
            font_size=28,
            color=YELLOW
        ).move_to(
            eixo.c2p(-0.5, 0) + UP * 0.3
        )

        self.play(
            FadeIn(rotulo_identidade_ponto),
            FadeIn(texto_identidade_ponto),
            FadeIn(rotulo_raio),
            run_time=1.5
        )
        self.wait(2)

        # ------------------------------------------
        # APRESENTAÇÃO DA IDENTIDADE DE EULER
        # ------------------------------------------

        titulo_identidade = Text(
    "A identidade de Euler",
    font_size=26,
    color=YELLOW
).move_to([4.6, 3., 0])

        texto_formula = Text(
            "Pela fórmula de Euler:",
            font_size=25
        )

        formula_euler_final = MathTex(
            r"e^{i\theta}=\cos\theta+i\sin\theta",
            font_size=32
        )

        caso_particular = MathTex(
            r"e^{i\pi}=\cos\pi+i\sin\pi",
            font_size=34
        )

        resultado = MathTex(
            r"e^{i\pi}=-1",
            font_size=36,
            color=YELLOW
        )

        identidade_final = MathTex(
            r"e^{i\pi}+1=0",
            font_size=45,
            color=YELLOW
        )

        # Organiza as fórmulas em um bloco vertical.
        bloco_formula_final = VGroup(
            texto_formula,
            formula_euler_final,
            caso_particular,
            resultado,
            identidade_final
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.40
        )
    
        # Posiciona o bloco mais à direita, afastado do plano.
                # Posiciona o bloco de fórmulas mais à direita.
        bloco_formula_final.arrange(
        DOWN,
        aligned_edge=LEFT,
        buff=0.30

)

        bloco_formula_final.scale(0.75).move_to([5.4, 0.3, 0])
        
        self.play(
            FadeIn(titulo_identidade),
            run_time=1.2
        )

        self.play(
            Write(texto_formula),
            run_time=1
        )

        self.play(
            Write(formula_euler_final),
            run_time=2
        )
        self.wait(2)

        self.play(
            Write(caso_particular),
            run_time=1.8
        )
        self.wait(1.5)

        self.play(
            Write(resultado),
            run_time=1.5
        )
        self.wait(1.5)

                # Define a posição da identidade final, abaixo da fórmula anterior.
        identidade_final.move_to(
            resultado.get_center() + DOWN * 1.15 + RIGHT * 0.35
        )

        # Cria uma cópia para preservar e manter visível a fórmula anterior.
        copia_resultado = resultado.copy()
        self.add(copia_resultado)

        # Transforma a cópia na identidade de Euler.
        self.play(
            TransformMatchingTex(
                copia_resultado,
                identidade_final
            ),
            run_time=2
        )

        # Cria o retângulo ao redor da identidade transformada.
        retangulo_identidade = SurroundingRectangle(
            identidade_final,
            color=YELLOW,
            buff=0.18,
            stroke_width=3
        )

        self.play(
            Create(retangulo_identidade),
            run_time=1
        )

        self.wait(5)

