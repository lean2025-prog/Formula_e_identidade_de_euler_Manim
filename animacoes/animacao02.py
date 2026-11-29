from manim import *
import numpy as np


class MultiplicacaoGeometrica(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        dourado = "#FFD45C"
        turquesa = "#4CC9E8"
        azul = "#79A9FF"
        branco = WHITE
        grade = "#252525"

        # ==================================================
        # PRIMEIRA TELA: INTERPRETAÇÃO GEOMÉTRICA
        # ==================================================

        titulo1 = Text(
            "A interpretação geométrica da multiplicação",
            font="DejaVu Serif",
            color=dourado
        ).scale(0.52)

        titulo1.move_to(UP * 3.25)

        plano1 = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=5.4,
            y_length=5.4,
            axis_config={
                "color": branco,
                "stroke_width": 1.2,
                "include_ticks": True,
                "include_numbers": False,
            },
            tips=False,
        )

        plano1.move_to(LEFT * 3.0 + DOWN * 0.25)

        grade1 = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=5.4,
            y_length=5.4,
            background_line_style={
                "stroke_color": grade,
                "stroke_width": 0.8,
                "stroke_opacity": 0.9,
            },
            axis_config={"stroke_opacity": 0},
        )

        grade1.move_to(plano1.get_center())

        rotulo_re1 = MathTex(
            r"\mathrm{Re}", color=branco
        ).scale(0.7)

        rotulo_re1.next_to(
            plano1.c2p(3, 0), RIGHT, buff=0.16
        )

        rotulo_im1 = MathTex(
            r"\mathrm{Im}", color=branco
        ).scale(0.7)

        rotulo_im1.next_to(
            plano1.c2p(0, 3), UP, buff=0.12
        )

        numeros_x1 = VGroup()

        for x in [-2, -1, 0, 1, 2]:
            numero = MathTex(
                str(x), color=branco
            ).scale(0.48)

            numero.next_to(
                plano1.c2p(x, 0), DOWN, buff=0.10
            )

            numeros_x1.add(numero)

        numeros_y1 = VGroup()

        for y in [-2, -1, 1, 2]:
            texto = rf"{'-' if y < 0 else ''}{abs(y)}i"

            numero = MathTex(
                texto, color=branco
            ).scale(0.48)

            numero.next_to(
                plano1.c2p(0, y), LEFT, buff=0.10
            )

            numeros_y1.add(numero)

        # Vetor z
        origem1 = plano1.c2p(0, 0)
        ponto_z1 = plano1.c2p(1.6, 1.2)

        vetor1 = Arrow(
            origem1,
            ponto_z1,
            buff=0,
            color=turquesa,
            stroke_width=3.5,
            max_tip_length_to_length_ratio=0.12
        )

        ponto_final1 = Dot(
            point=ponto_z1,
            radius=0.055,
            color=turquesa
        )

        rotulo_z1 = MathTex(
            "z", color=turquesa
        ).scale(0.75)

        rotulo_z1.next_to(
            ponto_final1, UP + RIGHT, buff=0.08
        )

        # Arco do argumento
        angulo1 = np.arctan2(1.2, 1.6)

        arco1 = Arc(
            radius=0.72,
            start_angle=0,
            angle=angulo1,
            arc_center=origem1,
            color=dourado,
            stroke_width=2.5
        )

        rotulo_theta1 = MathTex(
            r"\theta", color=dourado
        ).scale(0.75)

        rotulo_theta1.move_to(
            origem1 + RIGHT * 0.88 + UP * 0.24
        )

        # Fórmulas à direita
        formula_z1 = MathTex(
            r"z=r(\cos\theta+i\operatorname{sen}\theta)",
            color=turquesa
        ).scale(0.65)

        formula_w1 = MathTex(
            r"w=\rho(\cos\varphi+i\operatorname{sen}\varphi)",
            color=azul
        ).scale(0.65)

        formula_modulo1 = MathTex(
            r"|zw|=r\rho",
            color=dourado
        ).scale(0.85)

        formula_argumento1 = MathTex(
            r"\arg(zw)=\theta+\varphi"
            r"\quad\text{(módulo }360^\circ\text{)}",
            color=dourado
        ).scale(0.55)

        explicacao1 = Text(
            "Multiplicar por w gira por φ\n"
            "e multiplica o módulo por ρ.",
            font="DejaVu Serif",
            font_size=25,
            color=branco,
            line_spacing=1.3
        ).scale(0.85)

        observacao1 = MathTex(
            r"\text{Para }z\neq 0\text{ e }w\neq 0."
            r"\text{ Se }|w|=1,\text{ temos uma rotação pura.}",
            color=branco
        ).scale(0.58)

        # Posicionamento das fórmulas
        formula_z1.move_to(RIGHT * 2.8 + UP * 1.65)

        formula_w1.next_to(
            formula_z1, DOWN, buff=0.38
        )

        formula_modulo1.next_to(
            formula_w1, DOWN, buff=0.55
        )

        formula_argumento1.next_to(
            formula_modulo1, DOWN, buff=0.45
        )

        explicacao1.next_to(
            formula_argumento1, DOWN, buff=0.55
        )

        observacao1.move_to(DOWN * 3.25)

        # Entrada da primeira tela
        self.play(
            Write(titulo1),
            run_time=1.4
        )

        self.play(
            Create(grade1),
            Create(plano1),
            FadeIn(rotulo_re1),
            FadeIn(rotulo_im1),
            FadeIn(numeros_x1),
            FadeIn(numeros_y1),
            run_time=1.5
        )

        self.play(
            GrowArrow(vetor1),
            FadeIn(ponto_final1),
            FadeIn(rotulo_z1),
            run_time=1.2
        )

        self.play(
            Create(arco1),
            FadeIn(rotulo_theta1),
            run_time=0.8
        )

        self.play(
            Write(formula_z1),
            run_time=1
        )

        self.play(
            Write(formula_w1),
            run_time=1
        )

        self.play(
            Write(formula_modulo1),
            run_time=1
        )

        self.play(
            Write(formula_argumento1),
            run_time=1.5
        )

        self.play(
            Write(explicacao1),
            run_time=1.5
        )

        self.play(
            Write(observacao1),
            run_time=1.5
        )

        self.wait(3)

        # Transição entre as duas telas
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1.5
        )

        # ==================================================
        # SEGUNDA TELA: MULTIPLICAÇÃO POR i
        # ==================================================

        titulo2 = Text(
            "Multiplicação por i",
            font="DejaVu Serif",
            color=turquesa
        ).scale(0.65)

        titulo2.move_to(UP * 3.25)

        # Plano complexo
        plano2 = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6.0,
            y_length=6.0,
            axis_config={
                "color": branco,
                "stroke_width": 1.2,
                "include_ticks": True,
                "include_numbers": False,
            },
            tips=False,
        )

        plano2.move_to(LEFT * 3.0 + DOWN * 0.25)

        grade2 = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6.0,
            y_length=6.0,
            background_line_style={
                "stroke_color": grade,
                "stroke_width": 0.8,
                "stroke_opacity": 0.9,
            },
            axis_config={"stroke_opacity": 0},
        )

        grade2.move_to(plano2.get_center())

        # Rótulos dos eixos
        rotulo_re2 = MathTex(
            r"\mathrm{Re}", color=branco
        ).scale(0.7)

        rotulo_re2.next_to(
            plano2.c2p(3, 0), RIGHT, buff=0.16
        )

        rotulo_im2 = MathTex(
            r"\mathrm{Im}", color=branco
        ).scale(0.7)

        rotulo_im2.next_to(
            plano2.c2p(0, 3), UP, buff=0.12
        )

        # Números do eixo real
        numeros_x2 = VGroup()

        for x in [-2, -1, 0, 1, 2]:
            numero = MathTex(
                str(x), color=branco
            ).scale(0.48)

            numero.next_to(
                plano2.c2p(x, 0), DOWN, buff=0.10
            )

            numeros_x2.add(numero)

        # Números do eixo imaginário
        numeros_y2 = VGroup()

        for y in [-2, -1, 1, 2]:
            texto = rf"{'-' if y < 0 else ''}{abs(y)}i"

            numero = MathTex(
                texto, color=branco
            ).scale(0.48)

            numero.next_to(
                plano2.c2p(0, y), LEFT, buff=0.10
            )

            numeros_y2.add(numero)

        # Origem e posições dos vetores
        origem2 = plano2.c2p(0, 0)

        # Escala visual para aproximar a circunferência da terceira tela
        escala_visual2 = np.sqrt(5) * 0.9 / np.sqrt(2)

        ponto_z2 = origem2 + (
            plano2.c2p(1, 1) - origem2
        ) * escala_visual2

        ponto_zw2 = origem2 + (
            plano2.c2p(-1, 1) - origem2
        ) * escala_visual2

        # Circunferência de módulo constante
        circunferencia2 = Circle(
            radius=np.sqrt(2) * escala_visual2,
            color="#555555",
            stroke_width=1.5
        )

        circunferencia2.move_to(origem2)

        # Vetor inicial z = 1 + i
        vetor_z2 = Arrow(
            origem2,
            ponto_z2,
            buff=0,
            color=azul,
            stroke_width=3.5,
            max_tip_length_to_length_ratio=0.12
        )

        ponto_inicial2 = Dot(
            point=ponto_z2,
            radius=0.055,
            color=azul
        )

        rotulo_z2 = MathTex(
            "z", color=azul
        ).scale(0.75)

        rotulo_z2.next_to(
            ponto_inicial2, UP + RIGHT, buff=0.08
        )

        # Controle do ângulo da rotação
        angulo_inicial2 = PI / 4
        angulo_rotacao = ValueTracker(angulo_inicial2)

        # Arco que acompanha a rotação de 45° até 135°
        arco_rotacao = always_redraw(
            lambda: Arc(
                radius=0.85 * escala_visual2,
                start_angle=angulo_inicial2,
                angle=angulo_rotacao.get_value() - angulo_inicial2,
                arc_center=origem2,
                color=dourado,
                stroke_width=2.8
            )
        )

        # Vetor resultante em movimento
        vetor_resultado = always_redraw(
            lambda: Arrow(
                origem2,
                origem2 + (
                    plano2.c2p(
                        np.sqrt(2) * np.cos(
                            angulo_rotacao.get_value()
                        ),
                        np.sqrt(2) * np.sin(
                            angulo_rotacao.get_value()
                        )
                    ) - origem2
                ) * escala_visual2,
                buff=0,
                color=turquesa,
                stroke_width=3.5,
                max_tip_length_to_length_ratio=0.12
            )
        )

        # Ponto que acompanha o vetor resultante
        ponto_movel = always_redraw(
            lambda: Dot(
                point=origem2 + (
                    plano2.c2p(
                        np.sqrt(2) * np.cos(
                            angulo_rotacao.get_value()
                        ),
                        np.sqrt(2) * np.sin(
                            angulo_rotacao.get_value()
                        )
                    ) - origem2
                ) * escala_visual2,
                radius=0.055,
                color=turquesa
            )
        )

        # Rótulo do resultado
        rotulo_zw2 = MathTex(
            "zw", color=turquesa
        ).scale(0.75)

        rotulo_zw2.next_to(
            ponto_zw2, UP + LEFT, buff=0.08
        )

        # Fórmulas da segunda tela
        formula_z2a = MathTex(
            r"z=1+i",
            color=branco
        ).scale(0.65)

        formula_z2b = MathTex(
            r"z=\sqrt{2}[\cos(45^\circ)"
            r"+i\operatorname{sen}(45^\circ)]",
            color=branco
        ).scale(0.58)

        formula_w2a = MathTex(
            r"w=i",
            color=turquesa
        ).scale(0.65)

        formula_w2b = MathTex(
            r"w=1[\cos(90^\circ)"
            r"+i\operatorname{sen}(90^\circ)]",
            color=turquesa
        ).scale(0.58)

        formula_modulo2 = MathTex(
            r"|w|=1"
            r"\quad\bullet\quad"
            r"\varphi=+90^\circ",
            color=dourado
        ).scale(0.65)

        formula_produto2 = MathTex(
            r"(1+i)i=-1+i",
            color=turquesa
        ).scale(0.68)

        formula_resultado2 = MathTex(
            r"zw=\sqrt{2}[\cos(135^\circ)"
            r"+i\operatorname{sen}(135^\circ)]",
            color=turquesa
        ).scale(0.53)

        # Posicionamento das fórmulas
        formula_z2a.move_to(
            RIGHT * 2.8 + UP * 1.65
        )

        formula_z2b.next_to(
            formula_z2a, DOWN, buff=0.18
        )

        formula_w2a.next_to(
            formula_z2b, DOWN, buff=0.42
        )

        formula_w2b.next_to(
            formula_w2a, DOWN, buff=0.18
        )

        formula_modulo2.next_to(
            formula_w2b, DOWN, buff=0.38
        )

        formula_produto2.next_to(
            formula_modulo2, DOWN, buff=0.42
        )

        formula_resultado2.next_to(
            formula_produto2, DOWN, buff=0.28
        )

        # Texto inferior
        texto_rotacao = Text(
            "90° no sentido anti-horário",
            font="DejaVu Serif",
            font_size=25,
            color=turquesa
        ).scale(0.8)

        texto_rotacao.move_to(DOWN * 3.25)

        # Entrada da segunda tela
        self.play(
            Write(titulo2),
            run_time=1.4
        )

        self.play(
            Create(grade2),
            Create(plano2),
            FadeIn(rotulo_re2),
            FadeIn(rotulo_im2),
            FadeIn(numeros_x2),
            FadeIn(numeros_y2),
            run_time=1.5
        )

        # Circunferência e vetor inicial
        self.play(
            Create(circunferencia2),
            GrowArrow(vetor_z2),
            FadeIn(ponto_inicial2),
            FadeIn(rotulo_z2),
            run_time=1.5
        )

        # Fórmulas iniciais
        self.play(
            Write(formula_z2a),
            run_time=0.8
        )

        self.play(
            Write(formula_z2b),
            run_time=1
        )

        self.play(
            Write(formula_w2a),
            run_time=0.8
        )

        self.play(
            Write(formula_w2b),
            run_time=1
        )

        self.play(
            Write(formula_modulo2),
            run_time=1
        )

        self.wait(1)

        # Apresenta o vetor resultante e o arco
        self.add(
            arco_rotacao,
            vetor_resultado,
            ponto_movel
        )

        # Rotação de 90° no sentido anti-horário
        self.play(
            angulo_rotacao.animate.set_value(
                angulo_inicial2 + PI / 2
            ),
            run_time=2.5,
            rate_func=smooth
        )

        # Identifica o vetor resultante
        self.play(
            FadeIn(rotulo_zw2),
            run_time=0.8
        )

        # Apresentação do produto e do resultado
        self.play(
            Write(formula_produto2),
            run_time=1
        )

        self.play(
            Write(formula_resultado2),
            run_time=1.5
        )

        # Explicação da rotação
        self.play(
            Write(texto_rotacao),
            run_time=1.2
        )

        self.wait(3)

        # ==================================================
        # TERCEIRA TELA: ROTAÇÃO UTILIZANDO A FÓRMULA DE EULER
        # ==================================================

        # Transição para a terceira tela
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1.5
        )

        titulo3 = Text(
            "Rotação no plano complexo utilizando a fórmula de Euler",
            font="DejaVu Serif",
            color=dourado
        ).scale(0.62)

        titulo3.move_to(UP * 3.25)

        # Plano complexo
        plano3 = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=5.4,
            y_length=5.4,
            axis_config={
                "color": branco,
                "stroke_width": 1.2,
                "include_ticks": True,
                "include_numbers": False,
            },
            tips=False,
        )

        plano3.move_to(LEFT * 3.0 + DOWN * 0.25)

        grade3 = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=5.4,
            y_length=5.4,
            background_line_style={
                "stroke_color": grade,
                "stroke_width": 0.8,
                "stroke_opacity": 0.9,
            },
            axis_config={"stroke_opacity": 0},
        )

        grade3.move_to(plano3.get_center())

        # Rótulos dos eixos
        rotulo_re3 = MathTex(
            r"\mathrm{Re}", color=branco
        ).scale(0.7)

        rotulo_re3.next_to(
            plano3.c2p(3, 0), RIGHT, buff=0.16
        )

        rotulo_im3 = MathTex(
            r"\mathrm{Im}", color=branco
        ).scale(0.7)

        rotulo_im3.next_to(
            plano3.c2p(0, 3), UP, buff=0.12
        )

        # Números dos eixos
        numeros_x3 = VGroup()

        for x in [-2, -1, 0, 1, 2]:
            numero = MathTex(
                str(x), color=branco
            ).scale(0.48)

            numero.next_to(
                plano3.c2p(x, 0), DOWN, buff=0.10
            )

            numeros_x3.add(numero)

        numeros_y3 = VGroup()

        for y in [-2, -1, 1, 2]:
            texto = rf"{'-' if y < 0 else ''}{abs(y)}i"

            numero = MathTex(
                texto, color=branco
            ).scale(0.48)

            numero.next_to(
                plano3.c2p(0, y), LEFT, buff=0.10
            )

            numeros_y3.add(numero)

        # Número complexo inicial z = 2 + i
        origem3 = plano3.c2p(0, 0)

        x_inicial = 2
        y_inicial = 1

        modulo3 = np.sqrt(x_inicial**2 + y_inicial**2)
        angulo_inicial = np.arctan2(y_inicial, x_inicial)

        ponto_inicial3 = plano3.c2p(
            x_inicial, y_inicial
        )

        vetor_inicial3 = Arrow(
            origem3,
            ponto_inicial3,
            buff=0,
            color=azul,
            stroke_width=3.5,
            max_tip_length_to_length_ratio=0.12
        )

        ponto_z3 = Dot(
            point=ponto_inicial3,
            radius=0.055,
            color=azul
        )

        rotulo_z3 = MathTex(
            "z", color=azul
        ).scale(0.75)

        rotulo_z3.next_to(
            ponto_z3, UP + RIGHT, buff=0.08
        )

        # Circunferência que mantém o módulo constante
        circunferencia3 = Circle(
            radius=modulo3 * 0.9,
            color="#555555",
            stroke_width=1.5
        )

        circunferencia3.move_to(origem3)

        # Controle do ângulo de rotação
        angulo3 = ValueTracker(angulo_inicial)

        # Arco que acompanha a rotação
        arco3 = always_redraw(
            lambda: Arc(
                radius=0.85,
                start_angle=angulo_inicial,
                angle=angulo3.get_value() - angulo_inicial,
                arc_center=origem3,
                color=dourado,
                stroke_width=2.8
            )
        )

        # Vetor que acompanha o movimento
        vetor_rotacionado3 = always_redraw(
            lambda: Arrow(
                origem3,
                plano3.c2p(
                    modulo3 * np.cos(angulo3.get_value()),
                    modulo3 * np.sin(angulo3.get_value())
                ),
                buff=0,
                color=turquesa,
                stroke_width=3.5,
                max_tip_length_to_length_ratio=0.12
            )
        )

        ponto_rotacionado3 = always_redraw(
            lambda: Dot(
                point=plano3.c2p(
                    modulo3 * np.cos(angulo3.get_value()),
                    modulo3 * np.sin(angulo3.get_value())
                ),
                radius=0.055,
                color=turquesa
            )
        )

        # ==================================================
        # FÓRMULAS DA APLICAÇÃO
        # ==================================================

        formula_inicial3 = MathTex(
            r"z=2+i",
            color=azul
        ).scale(0.72)

        formula_euler3 = MathTex(
            r"e^{i\theta}=\cos\theta+i\operatorname{sen}\theta",
            color=dourado
        ).scale(0.48)

        formula_angulo3 = MathTex(
            r"\theta=60^\circ",
            color=dourado
        ).scale(0.62)

        formula_produto3 = MathTex(
            r"ze^{i\theta}=(2+i)e^{i60^\circ}",
            color=turquesa
        ).scale(0.56)

        formula_coordenadas3 = MathTex(
            r"z'=(2+i)\left(\frac12+i\frac{\sqrt3}{2}\right)",
            color=turquesa
        ).scale(0.46)

        formula_x3 = MathTex(
            r"x'=2\cos60^\circ-\operatorname{sen}60^\circ",
            color=branco
        ).scale(0.43)

        formula_y3 = MathTex(
            r"y'=2\operatorname{sen}60^\circ+\cos60^\circ",
            color=branco
        ).scale(0.43)

        resultado_x3 = MathTex(
            r"x'=1-\frac{\sqrt3}{2}\approx0{,}13",
            color=turquesa
        ).scale(0.52)

        resultado_y3 = MathTex(
            r"y'=\sqrt3+\frac12\approx2{,}23",
            color=turquesa
        ).scale(0.52)

        # --------------------------------------------------
        # DISTRIBUIÇÃO DOS BLOCOS DE FÓRMULAS
        # --------------------------------------------------

        # Bloco 1: número complexo inicial
        formula_inicial3.move_to(
            RIGHT * 2.8 + UP * 2.05
        )

        # Bloco 2: fórmula de Euler e ângulo da rotação
        formula_euler3.move_to(
            RIGHT * 2.15 + UP * 1.25
        )

        formula_angulo3.move_to(
            RIGHT * 5.0 + UP * 1.25
)

        # Bloco 3: aplicação da fórmula de Euler
        formula_produto3.move_to(
            RIGHT * 2.8 + UP * 0.35
        )

        formula_coordenadas3.move_to(
            RIGHT * 2.8 + DOWN * 0.40
        )

        # Bloco 4: cálculo das novas coordenadas
        formula_x3.move_to(
            RIGHT * 1.45 + DOWN * 1.35
        )

        formula_y3.move_to(
            RIGHT * 4.65 + DOWN * 1.35
        )

        # Resultados finais correspondentes a cada coordenada
        resultado_x3.next_to(
            formula_x3, DOWN, buff=0.38
        )

        resultado_y3.next_to(
            formula_y3, DOWN, buff=0.38
        )

        grupo_formulas3 = VGroup(
            formula_inicial3,
            formula_euler3,
            formula_angulo3,
            formula_produto3,
            formula_coordenadas3,
            formula_x3,
            formula_y3,
            resultado_x3,
            resultado_y3
        )

        grupo_formulas3.scale(1.20)
        grupo_formulas3.shift(RIGHT * 0.35)
        # Rótulo do ponto final
        rotulo_final3 = MathTex(
            r"z'", color=turquesa
        ).scale(0.75)

        ponto_final3 = plano3.c2p(
            x_inicial * np.cos(np.pi / 3) - y_inicial * np.sin(np.pi / 3),
            x_inicial * np.sin(np.pi / 3) + y_inicial * np.cos(np.pi / 3)
        )

        rotulo_final3.next_to(
            ponto_final3, UP + LEFT, buff=0.10
        )

        # Entrada da terceira tela
        self.play(
            Write(titulo3),
            run_time=1.4
        )

        self.play(
            Create(grade3),
            Create(plano3),
            FadeIn(rotulo_re3),
            FadeIn(rotulo_im3),
            FadeIn(numeros_x3),
            FadeIn(numeros_y3),
            run_time=1.5
        )

        self.play(
            Create(circunferencia3),
            GrowArrow(vetor_inicial3),
            FadeIn(ponto_z3),
            FadeIn(rotulo_z3),
            run_time=1.5
        )

        # Apresenta o complexo inicial e a fórmula de Euler
        self.play(
            Write(formula_inicial3),
            run_time=1
        )

        self.play(
            Write(formula_euler3),
            run_time=1.5
        )

        self.play(
            Write(formula_angulo3),
            run_time=1
        )

        self.wait(1)

        # Apresenta o vetor e o arco que acompanham a rotação
        self.add(
            arco3,
            vetor_rotacionado3,
            ponto_rotacionado3
        )

        # Rotação de 60 graus no sentido anti-horário
        self.play(
            angulo3.animate.set_value(
                angulo_inicial + PI / 3
            ),
            run_time=3,
            rate_func=smooth
        )

        # Identifica o ponto após a rotação
        self.play(
            FadeIn(rotulo_final3),
            FadeOut(rotulo_z3),
            run_time=0.8
        )

        # Mostra a multiplicação pela fórmula de Euler
        self.play(
            Write(formula_produto3),
            run_time=1.2
        )

        self.play(
            Write(formula_coordenadas3),
            run_time=1.5
        )

        # Apresenta as expressões das novas coordenadas
        self.play(
            Write(formula_x3),
            Write(formula_y3),
            run_time=1.5
        )

        self.play(
            Write(resultado_x3),
            Write(resultado_y3),
            run_time=1.5
        )

        self.wait(4)

# Transição para a apresentação do problema
        self.play(
    *[FadeOut(mob) for mob in self.mobjects],
    run_time=1.5
)

# APRESENTAÇÃO DO PROBLEMA

                # APRESENTAÇÃO DO PROBLEMA

        titulo = Text(
            "Problema: construção de um triângulo equilátero",
            font="DejaVu Serif",
            color=dourado
        ).scale(0.55)

        enunciado = Text(
            "Considere um triângulo equilátero ABC, com:",
            font="DejaVu Serif",
            font_size=28
        )

        coordenadas = MathTex(
            r"A=(1,2),\qquad B=(3,5)",
            color=turquesa
        )

        pergunta = Text(
            "Determine as coordenadas do terceiro vértice C.",
            font="DejaVu Serif",
            font_size=28
        )

        observacao = Text(
            "Existem duas soluções: C1 e C2.",
            font="DejaVu Serif",
            font_size=26,
            color=dourado
        )

        grupo = VGroup(
            titulo,
            enunciado,
            coordenadas,
            pergunta,
            observacao
        ).arrange(DOWN, buff=0.5)

        self.play(Write(grupo), run_time=5)
        self.wait(3)
        self.play(FadeOut(grupo))

        # APRESENTAÇÃO GEOMÉTRICA DO PROBLEMA

        titulo4 = Text(
            "Construção do triângulo equilátero",
            font="DejaVu Serif",
            color=dourado
        ).scale(0.6).to_edge(UP, buff=0.4)

        plano4 = Axes(
            x_range=[-2, 6, 1],
            y_range=[-1, 6, 1],
            x_length=6.4,
            y_length=5.6,
            axis_config={
                "color": branco,
                "include_numbers": True,
                "font_size": 20
            },
            tips=False
        ).move_to(LEFT * 3.3 + DOWN * 0.15)

        # Coordenadas dos vértices
        A = plano4.c2p(1, 2)
        B = plano4.c2p(3, 5)

        C1_coord = (
            (4 - 3 * np.sqrt(3)) / 2,
            (7 + 2 * np.sqrt(3)) / 2
        )

        C2_coord = (
            (4 + 3 * np.sqrt(3)) / 2,
            (7 - 2 * np.sqrt(3)) / 2
        )

        C1 = plano4.c2p(*C1_coord)
        C2 = plano4.c2p(*C2_coord)

        ponto_A = Dot(A, color=dourado)
        ponto_B = Dot(B, color=dourado)

        rotulo_A = MathTex("A", color=dourado).next_to(ponto_A, DOWN)
        rotulo_B = MathTex("B", color=dourado).next_to(ponto_B, UP)

        segmento_AB = Line(A, B, color=azul, stroke_width=4)

        
        # ==================================================
        # APRESENTAÇÃO E RESOLUÇÃO DO PROBLEMA
        # ==================================================

        titulo4 = Text(
            "Construção do triângulo equilátero",
            font="DejaVu Serif",
            color=dourado
        ).scale(0.6).to_edge(UP, buff=0.4)

        # Informações e fórmulas à direita do plano
        etapa1 = Text(
            "1. Identificando o vetor AB",
            font="DejaVu Serif",
            font_size=24,
            color=dourado
        ).scale(0.75).move_to(RIGHT * 3.1 + UP * 2.25)

        formula_pontos = MathTex(
            r"A=(1,2),\qquad B=(3,5)",
            color=branco
        ).scale(0.55).move_to(RIGHT * 3.1 + UP * 1.65)

        formula_vetor = MathTex(
            r"\overrightarrow{AB}=B-A=(3,5)-(1,2)",
            r"=(2,3)\quad\Rightarrow\quad z=2+3i",
            color=turquesa
        ).scale(0.43).arrange(DOWN, buff=0.18)

        formula_vetor.move_to(RIGHT * 3.1 + UP * 0.85)

        explicacao_vetor = Text(
            "Essa diferença representa o deslocamento\n"
            "de A até B, isto é, o vetor AB.",
            font="DejaVu Serif",
            font_size=21,
            color=branco,
            line_spacing=1.2
        ).scale(0.7).move_to(RIGHT * 3.1 + DOWN * 0.05)

        etapa2 = Text(
            "2. Realizando a rotação",
            font="DejaVu Serif",
            font_size=27,
            color=dourado
        ).scale(0.85).move_to(RIGHT * 3.1 + UP * 2.15)

        # Primeira explicação: rotação de +60°
        explicacao_rotacao = Text(
            "Para formar o triângulo equilátero,\n"
            "giramos o vetor AB em +60°.",
            font="DejaVu Serif",
            font_size=22,
            color=branco,
            line_spacing=1.3
        ).scale(0.72).move_to(RIGHT * 3.1 + UP * 1.25)

        formula_rotacao = MathTex(
            r"e^{i\pi/3}=\frac12+\frac{\sqrt3}{2}i",
            r"z'=z\cdot e^{i\pi/3}",
            color=turquesa
        ).scale(0.48).arrange(DOWN, buff=0.3)

        formula_rotacao.move_to(RIGHT * 3.1 + UP * 0.25)

        # Segunda explicação: rotação de -60°
        explicacao_rotacao_c2 = Text(
            "Também podemos girar o vetor AB\n"
            "em -60°, no sentido horário.",
            font="DejaVu Serif",
            font_size=27,
            color=branco,
            line_spacing=1.3
        ).scale(0.72).move_to(RIGHT * 3.1 + UP * 1.25)

        formula_rotacao_c2 = MathTex(
            r"e^{-i\pi/3}=\frac12-\frac{\sqrt3}{2}i",
            r"z'_2=z\cdot e^{-i\pi/3}",
            color=dourado
        ).scale(0.48).arrange(DOWN, buff=0.3)

        formula_rotacao_c2.move_to(formula_rotacao.get_center())
                
        # Apresentação do plano e dos pontos conhecidos
        self.play(
            Write(titulo4),
            Create(plano4),
            run_time=1.5
        )

        self.play(
            FadeIn(ponto_A),
            FadeIn(ponto_B),
            Write(rotulo_A),
            Write(rotulo_B),
            Create(segmento_AB),
            run_time=1.5
        )

        # Etapa 1: representação do vetor AB
        self.play(
            Write(etapa1),
            Write(formula_pontos),
            run_time=1.5
        )

        self.play(
            Write(formula_vetor),
            run_time=1.5
        )

        self.play(
            Write(explicacao_vetor),
            run_time=2
        )

        self.wait(2)

        # Transição da etapa 1 para a etapa 2
        self.play(
            FadeOut(etapa1),
            FadeOut(formula_pontos),
            FadeOut(formula_vetor),
            FadeOut(explicacao_vetor),
            run_time=1.2
        )

        # Etapa 2: explicação da rotação
        # Etapa 2: primeira possibilidade de rotação
        self.play(
            Write(etapa2),
            Write(explicacao_rotacao),
            run_time=2
        )

        self.play(
            Write(formula_rotacao),
            run_time=1.5
        )

        self.wait(2)

        # Primeira rotação: +60 graus
        vetor1 = Arrow(
            A, B,
            buff=0,
            color=azul,
            stroke_width=4
        )

        explicacao_c1 = Text(
            "Rotação de +60°:\n"
            "sentido anti-horário.",
            font="DejaVu Serif",
            font_size=22,
            color=turquesa
        ).scale(0.75).move_to(RIGHT * 3.1 + DOWN * 1.35)

        self.add(vetor1)

        self.play(
            Rotate(
                vetor1,
                angle=PI / 3,
                about_point=A
            ),
            FadeIn(explicacao_c1),
            run_time=2.5
        )

        ponto_C1 = Dot(C1, color=turquesa)
        rotulo_C1 = MathTex(
            "C_1", color=turquesa
        ).next_to(ponto_C1, UP)

        triangulo1 = Polygon(
            A, B, C1,
            color=turquesa,
            stroke_width=3
        )

        self.play(
            FadeIn(ponto_C1),
            Write(rotulo_C1),
            Create(triangulo1),
            run_time=1.5
        )

        self.wait(2)

        # Retira a primeira explicação e apresenta a segunda
        self.play(
            FadeOut(explicacao_rotacao),
            FadeOut(formula_rotacao),
            FadeOut(explicacao_c1),
            run_time=1.2
        )

        self.play(
            Write(explicacao_rotacao_c2),
            Write(formula_rotacao_c2),
            run_time=1.5
        )

        self.wait(2)

        # Segunda rotação: -60 graus
        vetor2 = Arrow(
            A, B,
            buff=0,
            color=azul,
            stroke_width=4
        )

        explicacao_c2 = Text(
            "Rotação de -60°:\n"
            "sentido horário.",
            font="DejaVu Serif",
            font_size=22,
            color=dourado
        ).scale(0.75).move_to(RIGHT * 3.1 + DOWN * 1.35)

        self.add(vetor2)

        self.play(
            Rotate(
                vetor2,
                angle=-PI / 3,
                about_point=A
            ),
            FadeIn(explicacao_c2),
            run_time=2.5
        )

        ponto_C2 = Dot(C2, color=dourado)
        rotulo_C2 = MathTex(
            "C_2", color=dourado
        ).next_to(ponto_C2, DOWN)

        triangulo2 = Polygon(
            A, B, C2,
            color=dourado,
            stroke_width=3
        )

        self.play(
            FadeIn(ponto_C2),
            Write(rotulo_C2),
            Create(triangulo2),
            run_time=1.5
        )

        self.wait(2)

                # ==================================================
        # TRANSIÇÃO PARA A ETAPA 3
        # ==================================================

        self.play(
            FadeOut(etapa2),
            FadeOut(explicacao_rotacao_c2),
            FadeOut(formula_rotacao_c2),
            FadeOut(explicacao_c2),
            run_time=1.5
        )

        # ==================================================
        # ETAPA 3: CÁLCULO DAS COORDENADAS
        # ==================================================

                # ==================================================
        # ETAPA 3: CÁLCULO DAS COORDENADAS
        # ==================================================

        # Título
                # ==================================================
        # ETAPA 3: CÁLCULO DAS COORDENADAS
        # ==================================================

        # Título
                # ==================================================
        # ETAPA 3: CÁLCULO DAS COORDENADAS
        # ==================================================

        # Título
        # ==================================================
# ETAPA 3: CÁLCULO DAS COORDENADAS
# ==================================================

# Título
        # ==================================================
# ETAPA 3: CÁLCULO DAS COORDENADAS
# ==================================================

# Título
        # ==================================================
# ETAPA 3: CÁLCULO DAS COORDENADAS
# ==================================================

# Título
        etapa3 = Text(
            "3. Calculando os vértices",
            font="DejaVu Serif",
            font_size=30,
            color=dourado
        ).scale(0.78).move_to(RIGHT * 3.1 + UP * 2.55)

        # Explicação inicial
        explicacao_soma = Text(
            "O produto obtido representa o vetor AC1.\n"
            "Para encontrar C1, somamos as\n"
            "coordenadas do ponto A.",
            font="DejaVu Serif",
            font_size=25,
            color=branco,
            line_spacing=1.2
        ).scale(0.60).move_to(RIGHT * 3.1 + UP * 1.55)

        # Cálculo de C1
        formula_c1 = MathTex(
            r"z'=(2+3i)e^{i\pi/3}",
            r"=1-\frac{3\sqrt3}{2}"
            r"+\left(\frac32+\sqrt3\right)i",
            color=turquesa
        ).scale(0.52).arrange(DOWN, buff=0.18)

        formula_c1.move_to(RIGHT * 3.1 + UP * 0.25)

        resultado_c1 = MathTex(
            r"C_1=(1,2)+"
            r"\left(1-\frac{3\sqrt3}{2},"
            r"\frac32+\sqrt3\right)",
            r"=\left(\frac{4-3\sqrt3}{2},"
            r"\frac{7+2\sqrt3}{2}\right)",
            color=turquesa
        ).scale(0.47).arrange(DOWN, buff=0.18)

        resultado_c1.move_to(RIGHT * 3.1 + DOWN * 1.15)

        # Apresentação do cálculo de C1
        self.play(
            Write(etapa3),
            Write(explicacao_soma),
            run_time=2
        )

        self.play(
            Write(formula_c1),
            run_time=1.5
        )

        self.play(
            Write(resultado_c1),
            run_time=1.5
        )

        self.wait(3)

        # Retira o cálculo de C1
        self.play(
            FadeOut(explicacao_soma),
            FadeOut(formula_c1),
            FadeOut(resultado_c1),
            run_time=1.2
        )

        # Explicação do cálculo de C2
        explicacao_soma_c2 = Text(
            "De maneira análoga, utilizamos\n"
            "a rotação de -60° para encontrar\n"
            "as coordenadas do segundo vértice.",
            font="DejaVu Serif",
            font_size=25,
            color=branco,
            line_spacing=1.2
        ).scale(0.60).move_to(RIGHT * 3.1 + UP * 1.55)

        # Cálculo de C2
        formula_c2 = MathTex(
            r"z'_2=(2+3i)e^{-i\pi/3}",
            r"=1+\frac{3\sqrt3}{2}"
            r"+\left(\frac32-\sqrt3\right)i",
            color=dourado
        ).scale(0.52).arrange(DOWN, buff=0.18)

        formula_c2.move_to(RIGHT * 3.1 + UP * 0.25)

        resultado_c2 = MathTex(
            r"C_2=(1,2)+"
            r"\left(1+\frac{3\sqrt3}{2},"
            r"\frac32-\sqrt3\right)",
            r"=\left(\frac{4+3\sqrt3}{2},"
            r"\frac{7-2\sqrt3}{2}\right)",
            color=dourado
        ).scale(0.47).arrange(DOWN, buff=0.18)

        resultado_c2.move_to(RIGHT * 3.1 + DOWN * 1.15)

        # Apresentação do cálculo de C2
        self.play(
            Write(explicacao_soma_c2),
            run_time=1.5
        )

        self.play(
            Write(formula_c2),
            run_time=1.5
        )

        self.play(
            Write(resultado_c2),
            run_time=1.5
        )

        self.wait(4)
