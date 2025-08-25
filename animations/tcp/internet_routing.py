from manim import *

# ------------------------------------------------------------
# Postal → Networking Analogy (Manim CE 0.18+)
# 4K/60 tip (CLI): manim -pqh -r 3840,2160 -f -s --fps 60 this_file.py NetworkAnalogy
# ------------------------------------------------------------

# Palette
BG    = "#0E1117"
INK   = "#E6EDF3"
ACC   = "#00D1FF"  # highlight cyan
GOOD  = "#6BE675"  # router/computer accent
MID1  = "#7AA2F7"  # road
MID2  = "#F7B82B"  # air
MID3  = "#7AA2F7"  # road

class NetworkAnalogy(Scene):
    def construct(self):
        self.camera.background_color = BG

        # ---------- Helpers
        def house(label_top="Billu", address="221B, Baker Street"):
            """Simple house: roof + body + door, with name+address below."""
            body = RoundedRectangle(corner_radius=0.1, width=1.8, height=1.2, stroke_width=4, color=INK)
            roof = Polygon(
                body.get_left()+UP*0.2,
                body.get_right()+UP*0.2,
                body.get_top()+UP*0.8,
                stroke_width=4, color=INK
            )
            door = RoundedRectangle(corner_radius=0.05, width=0.35, height=0.6, stroke_width=4, color=INK)
            door.set_fill(INK, opacity=0.05).move_to(body.get_bottom()+UP*0.35)
            home = VGroup(body, roof, door)

            name_t = Text(label_top, font="Inter", weight=BOLD, color=INK).scale(0.5)
            addr_t = Text(address, font="Inter", color=INK).scale(0.36)
            label = VGroup(name_t, addr_t).arrange(DOWN, buff=0.08).next_to(home, DOWN, buff=0.18)
            return VGroup(home, label)

        def post_office(name="Post Office"):
            """Circular PO badge with a tiny envelope icon inside."""
            circ = Circle(radius=0.45, color=INK, stroke_width=4)
            # make a tiny envelope from primitives for portability
            env_a = Polygon(
                LEFT*0.22+DOWN*0.10, RIGHT*0.22+DOWN*0.10,
                RIGHT*0.22+UP*0.10,  LEFT*0.22+UP*0.10,
                color=INK, stroke_width=3
            )
            env_b = Polygon(
                LEFT*0.22+UP*0.10, ORIGIN, RIGHT*0.22+UP*0.10,
                color=INK, stroke_width=3
            )
            env = VGroup(env_a, env_b).scale(0.8)
            icon = VGroup(circ, env)

            t = Text(name, font="Inter", color=INK).scale(0.42)
            t.next_to(icon, DOWN, buff=0.12)
            return VGroup(icon, t)


        def router(name="Router"):
            """Rounded box w/ LED dots."""
            box = RoundedRectangle(corner_radius=0.15, width=1.6, height=0.9, color=GOOD, stroke_width=4)
            leds = VGroup(*[Dot(point=box.get_left()+RIGHT*(0.5+i*0.25)+DOWN*0.2, radius=0.05, color=GOOD) for i in range(4)])
            icon = VGroup(box, leds)
            t = Text(name, font="Inter", color=INK).scale(0.42).next_to(icon, DOWN, buff=0.12)
            return VGroup(icon, t)

        def computer(name="Computer"):
            """Minimal monitor icon."""
            screen = RoundedRectangle(corner_radius=0.12, width=1.8, height=1.1, color=GOOD, stroke_width=4)
            stand  = VGroup(
                Line(ORIGIN, DOWN*0.25, color=GOOD, stroke_width=4),
                RoundedRectangle(corner_radius=0.06, width=0.8, height=0.12, color=GOOD, stroke_width=4).next_to(DOWN*0.25, DOWN, buff=0)
            ).move_to(screen.get_bottom()+DOWN*0.25)
            icon = VGroup(screen, stand)
            t = Text(name, font="Inter", color=INK).scale(0.48).next_to(icon, DOWN, buff=0.15)
            return VGroup(icon, t)

        def medium_label(text, color=INK):
            return Text(text, font="Inter", color=color).scale(0.38)

        def parcel(label="Parcel"):
            box = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.35, color=ACC, stroke_width=4)
            tape = Line(box.get_top()+DOWN*0.08+LEFT*0.16, box.get_bottom()+UP*0.08+RIGHT*0.16, color=ACC, stroke_width=4)
            tag  = Polygon(RIGHT*0.18+UP*0.12, RIGHT*0.28+UP*0.17, RIGHT*0.32+UP*0.0, RIGHT*0.22+DOWN*0.05, color=ACC, stroke_width=3)
            t    = Text(label, font="Inter", color=ACC).scale(0.32).next_to(box, UP, buff=0.06)
            return VGroup(box, tape, tag, t)

        # ---------- Layout
        # Left & right houses
        house_L = house("Billu", "12, Lake View").scale(0.95).to_edge(LEFT).shift(RIGHT*0.7+DOWN*0.5)
        house_R = house("Tillu", "45, River Bend").scale(0.95).to_edge(RIGHT).shift(LEFT*0.7+DOWN*0.5)

        # Three hops (post offices) along a slight arc for visual interest
        po1 = post_office("Post Office 1")
        po2 = post_office("Post Office 2")
        po3 = post_office("Post Office 3")
        # Position them between houses
        mid_y = 1.0
        span = 10.0
        po1.move_to(LEFT*span*0.18 + UP*mid_y)
        po2.move_to(RIGHT*0 + UP*(mid_y+0.3))
        po3.move_to(RIGHT*span*0.18 + UP*mid_y)

        # Edges (medium)
        e_L_1 = Line(house_L[0].get_top()+UP*0.2, po1[0].get_bottom()+DOWN*0.1, color=MID1, stroke_width=6)
        e_1_2 = Line(po1[0].get_right()+RIGHT*0.1, po2[0].get_left()+LEFT*0.1, color=MID2, stroke_width=6)
        e_2_3 = Line(po2[0].get_right()+RIGHT*0.1, po3[0].get_left()+LEFT*0.1, color=MID1, stroke_width=6)
        e_3_R = Line(po3[0].get_bottom()+DOWN*0.1, house_R[0].get_top()+UP*0.2, color=MID3, stroke_width=6)

        # Medium labels
        l_L_1 = medium_label("Road", color=MID1).next_to(e_L_1, LEFT, buff=0.2).shift(UP*0.2)
        l_1_2 = medium_label("Air",  color=MID2).next_to(e_1_2, UP,   buff=0.2)
        l_2_3 = medium_label("Road", color=MID1).next_to(e_2_3, DOWN, buff=0.2)
        l_3_R = medium_label("Road", color=MID3).next_to(e_3_R, RIGHT,buff=0.2).shift(UP*0.1)

        # ---------- Build the postal world
        title = Text("Sending a parcel..", font="Inter", weight=BOLD, color=INK).scale(0.8).to_edge(UP).shift(DOWN*0.3)
        self.play(Write(title), run_time=1.0)

        self.play(
            LaggedStart(
                FadeIn(house_L, shift=LEFT*0.4),
                FadeIn(house_R, shift=RIGHT*0.4),
                lag_ratio=0.2
            ), run_time=1.2
        )

        self.play(LaggedStart(
            Create(po1), Create(po2), Create(po3), lag_ratio=0.2
        ), run_time=1.2)

        self.play(
            Create(e_L_1), FadeIn(l_L_1, shift=DOWN*0.1),
            Create(e_1_2), FadeIn(l_1_2, shift=DOWN*0.1),
            Create(e_2_3), FadeIn(l_2_3, shift=UP*0.1),
            Create(e_3_R), FadeIn(l_3_R, shift=UP*0.1),
            run_time=1.8
        )

        # ---------- Send the parcel
        pkg = parcel("Parcel")
        start_point = e_L_1.get_start()
        pkg.move_to(start_point)

        # # Emphasize source -> destination
        # glow_src = SurroundingRectangle(house_L[0], color=ACC, buff=0.15, stroke_width=6).set_opacity(0.6)
        # glow_dst = SurroundingRectangle(house_R[0], color=ACC, buff=0.15, stroke_width=6).set_opacity(0.0)
        # self.play(Create(glow_src), FadeIn(pkg, scale=0.8), run_time=0.8)

        # Helper to move the parcel along an edge with small hop-in/out
        def travel(edge: Line, rt=1.1):
            path = edge.copy()
            self.play(MoveAlongPath(pkg, path, rate_func=linear), run_time=rt)

        travel(e_L_1, rt=1.2)
        travel(e_1_2, rt=1.0)
        travel(e_2_3, rt=1.0)
        travel(e_3_R, rt=1.2)

        # self.play(ReplacementTransform(glow_src, glow_dst), run_time=0.6)
        self.play(Indicate(house_R[0], color=ACC), run_time=0.6)
        self.wait(0.3)

        # ---------- Transition: Postal → Networking
        subtitle = Text("…is like how computers send data to each other.", font="Inter", color=INK).scale(0.6)
        subtitle.next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(subtitle, shift=UP*0.2), run_time=0.8)

        # Create target computer/routers to morph toward
        comp_L = computer("Computer 1").scale(0.95).move_to(house_L.get_center())
        comp_R = computer("Computer 2").scale(0.95).move_to(house_R.get_center())
        r1 = router("Router 1").move_to(po1.get_center())
        r2 = router("Router 2").move_to(po2.get_center())
        r3 = router("Router 3").move_to(po3.get_center())

        # Labels for media -> physical layer terms
        pl_L_1 = medium_label("Physical Link", color=INK).move_to(l_L_1.get_center())
        pl_1_2 = medium_label("Physical Link", color=INK).move_to(l_1_2.get_center())
        pl_2_3 = medium_label("Physical Link", color=INK).move_to(l_2_3.get_center())
        pl_3_R = medium_label("Physical Link", color=INK).move_to(l_3_R.get_center())

        # Parcel → Packet
        pkt = parcel("Packet")  # reuse style, rename
        pkt.move_to(pkg.get_center())

        # Morph sequence
        self.play(
            TransformMatchingShapes(house_L, comp_L),
            TransformMatchingShapes(house_R, comp_R),
            lag_ratio=0.05, run_time=1.4
        )
        self.play(
            TransformMatchingShapes(po1, r1),
            TransformMatchingShapes(po2, r2),
            TransformMatchingShapes(po3, r3),
            run_time=1.2
        )

        # Recolor edges to neutral + glow routers
        for e in [e_L_1, e_1_2, e_2_3, e_3_R]:
            e.set_color(INK).set_stroke(width=5)
        self.play(
            *[Flash(rr[0], color=GOOD, line_length=0.2) for rr in [r1, r2, r3]],
            run_time=0.8
        )

        # Medium labels -> "Physical Link"
        self.play(
            ReplacementTransform(l_L_1, pl_L_1),
            ReplacementTransform(l_1_2, pl_1_2),
            ReplacementTransform(l_2_3, pl_2_3),
            ReplacementTransform(l_3_R, pl_3_R),
            run_time=0.8
        )

        # Parcel label → Packet + cyan accent
        self.play(Transform(pkg, pkt), run_time=0.6)

        # Optional: fly the packet again to reinforce the mapping
        self.play(MoveAlongPath(pkg, e_L_1, rate_func=linear), run_time=0.9)
        self.play(MoveAlongPath(pkg, e_1_2, rate_func=linear), run_time=0.8)
        self.play(MoveAlongPath(pkg, e_2_3, rate_func=linear), run_time=0.8)
        self.play(MoveAlongPath(pkg, e_3_R, rate_func=linear), run_time=0.9)
        self.wait(0.3)

        # Final labels: explicit mapping
        map_lines = VGroup(
            Text("Address → IP Address", font="Inter", color=INK).scale(0.44),
            Text("Post Offices → Routers", font="Inter", color=INK).scale(0.44),
            Text("Road/Air/Road → Physical Links", font="Inter", color=INK).scale(0.44),
            Text("Parcel → Packet", font="Inter", color=ACC).scale(0.48),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_corner(DOWN).shift(UP*0.2+RIGHT*0.3)

        card = RoundedRectangle(corner_radius=0.15, width=5.8, height=map_lines.height+0.6, color=INK, stroke_width=3)
        card.set_fill(color="#FFFFFF", opacity=0.03).move_to(map_lines.get_center())
        self.play(FadeIn(card, shift=RIGHT*0.1), FadeIn(map_lines, shift=RIGHT*0.1), run_time=0.8)

        # Gentle outro highlight
        self.play(
            AnimationGroup(
                Indicate(comp_L[0], color=GOOD),
                Indicate(r1[0], color=GOOD),
                Indicate(r2[0], color=GOOD),
                Indicate(r3[0], color=GOOD),
                Indicate(comp_R[0], color=GOOD),
                lag_ratio=0.2
            ),
            run_time=1.6
        )
        self.wait(0.6)
