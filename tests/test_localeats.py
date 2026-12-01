import re
from playwright.sync_api import Page, expect

# Responsável: Gabriele de Quadros Lapischies
def test_finalizar_pedido(page: Page) -> None:
    page.goto("https://local-eats-unisenac.vercel.app/static/login.html")
    page.get_by_role("textbox", name="teste@teste.com").fill("heber@gmail.com")
    page.get_by_role("textbox", name="Sua senha secreta").fill("senha123")
    page.locator("#loginForm").get_by_role("button", name="Entrar").click()
    page.get_by_role("button", name="Brasileira").click()
    page.get_by_role("link", name="Restaurante Sabor 8").click()
    page.get_by_role("button", name=" Adicionar").first.click()
    page.get_by_role("button", name="Finalizar Pedido").click()
    
    expect(page.get_by_role("heading", name="Pedido Realizado!")).to_be_visible()

# Responsável: Gabriele de Quadros Lapischies
def test_visualizar_pedido(page: Page) -> None:
    page.goto("https://local-eats-unisenac.vercel.app/static/login.html")
    page.get_by_role("textbox", name="teste@teste.com").fill("heber@gmail.com")
    page.get_by_role("textbox", name="Sua senha secreta").fill("senha123")
    page.locator("#loginForm").get_by_role("button", name="Entrar").click()
    page.get_by_role("link", name="Meus Pedidos").click()
    
    expect(page.get_by_text("Total Estimado: R$").nth(2)).to_be_visible()

