import flet as ft
import asyncio
import random

def main(page: ft.Page):
    page.title = "Memory Match Game"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 40
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # --- Game State ---
    base_icons = [
        ft.Icons.FAVORITE, ft.Icons.STAR, ft.Icons.LIGHTBULB, ft.Icons.PETS,
        ft.Icons.ROCKET_LAUNCH, ft.Icons.SUNNY, ft.Icons.ANCHOR, ft.Icons.MUSIC_NOTE
    ]
    
    game_icons = base_icons * 2
    random.shuffle(game_icons)

    revealed_cards = []
    matched_pairs = 0
    is_animating = False

    # --- UI Elements ---
    title = ft.Text("Memory Match", size=42, weight=ft.FontWeight.W_900, color=ft.Colors.WHITE)
    status_text = ft.Text("Find all 8 matching pairs!", size=20, color=ft.Colors.GREY_400)
    
    grid_column = ft.Column(spacing=10, alignment=ft.MainAxisAlignment.CENTER)
    cards = []

    # --- Game Logic ---
    async def card_clicked(e):
        nonlocal is_animating, matched_pairs
        
        clicked_container: ft.Container = e.control
        idx: int = int(clicked_container.data) # type: ignore
        
        if is_animating or clicked_container.bgcolor != ft.Colors.BLUE_900:
            return

        clicked_container.bgcolor = ft.Colors.BLUE_400
        clicked_container.content = ft.Icon(game_icons[idx], color=ft.Colors.WHITE, size=40)
        page.update()

        revealed_cards.append(clicked_container)

        if len(revealed_cards) == 2:
            is_animating = True 
            
            card1: ft.Container = revealed_cards[0]
            card2: ft.Container = revealed_cards[1]
            
            # Read the indices from the cards' data properties, 
            # then compare the underlying game_icons array directly!
            idx1 = int(card1.data) # type: ignore
            idx2 = int(card2.data) # type: ignore

            if game_icons[idx1] == game_icons[idx2]:
                # MATCH FOUND!
                card1.bgcolor = ft.Colors.GREEN_600
                card2.bgcolor = ft.Colors.GREEN_600
                matched_pairs += 1
                
                if matched_pairs == 8:
                    status_text.value = " You won! Great memory!"
                    status_text.color = ft.Colors.GREEN_400
                    btn_restart.visible = True
            else:
                # NO MATCH
                await asyncio.sleep(1)
                
                card1.bgcolor = ft.Colors.BLUE_900
                card1.content = ft.Icon(ft.Icons.QUESTION_MARK, color=ft.Colors.WHITE54, size=40)
                
                card2.bgcolor = ft.Colors.BLUE_900
                card2.content = ft.Icon(ft.Icons.QUESTION_MARK, color=ft.Colors.WHITE54, size=40)

            revealed_cards.clear()
            is_animating = False
            page.update()

    def restart_game(e):
        nonlocal matched_pairs, is_animating, revealed_cards, game_icons
        
        matched_pairs = 0
        is_animating = False
        revealed_cards.clear()
        random.shuffle(game_icons)
        
        status_text.value = "Find all 8 matching pairs!"
        status_text.color = ft.Colors.GREY_400
        btn_restart.visible = False
        
        for idx, card in enumerate(cards):
            card.bgcolor = ft.Colors.BLUE_900
            card.content = ft.Icon(ft.Icons.QUESTION_MARK, color=ft.Colors.WHITE54, size=40)
            
        page.update()

    btn_restart = ft.Button(
        content=ft.Text("Play Again"), 
        icon=ft.Icons.RESTART_ALT, 
        on_click=restart_game, 
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.BLUE_700,
        visible=False
    )

    # --- Build the 4x4 Grid ---
    card_index = 0
    for r in range(4):
        row = ft.Row(spacing=10, alignment=ft.MainAxisAlignment.CENTER)
        for c in range(4):
            card = ft.Container(
                content=ft.Icon(ft.Icons.QUESTION_MARK, size=40, color=ft.Colors.WHITE54),
                alignment=ft.Alignment(0, 0),
                width=80,
                height=80,
                bgcolor=ft.Colors.BLUE_900,
                border_radius=10,
                data=card_index, 
                on_click=card_clicked,
                animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT)
            )
            cards.append(card)
            row.controls.append(card)
            card_index += 1
            
        grid_column.controls.append(row)

    # --- Render Application ---
    page.add(
        title,
        status_text,
        ft.Container(height=20),
        grid_column,
        ft.Container(height=20),
        btn_restart
    )

ft.run(main)