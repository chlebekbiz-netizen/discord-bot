import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv

# =====================
# ENV
# =====================
load_dotenv()
TOKEN = os.getenv("MTQ1OTk1MDAzMTA2MTkxMzcyNw.G2ZczB.FwfskwBlzNKykIjSF_0rjCl446-jV7OEZYs9GE")

# =====================
# BOT
# =====================
intents = discord.Intents.default()

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()
        print("✅ Komendy zsynchronizowane")

bot = MyBot()

@bot.event
async def on_ready():
    print(f"🤖 Zalogowano jako {bot.user}")

# =====================
# FUNKCJE POMOCNICZE
# =====================
def gwiazdki(ilosc: int):
    return "⭐" * ilosc

# =====================
# /OPINIA
# =====================
@bot.tree.command(name="opinia", description="Dodaj opinię o zakupie")
@app_commands.describe(
    tresc="Treść opinii",
    czas="Czas oczekiwania (1-5)",
    przebieg="Przebieg zamówienia (1-5)",
    obsluga="Obsługa klienta (1-5)"
)
async def opinia(
    interaction: discord.Interaction,
    tresc: str,
    czas: app_commands.Range[int, 1, 5],
    przebieg: app_commands.Range[int, 1, 5],
    obsluga: app_commands.Range[int, 1, 5]
):
    embed = discord.Embed(
        title="🛒 RB × OPINIE",
        color=0x7b2cbf
    )

    embed.set_thumbnail(url=interaction.user.display_avatar.url)

    embed.add_field(name="👤 Twórca opinii:", value=interaction.user.mention, inline=False)
    embed.add_field(name="📝 Treść opinii:", value=f"```{tresc}```", inline=False)
    embed.add_field(name="⏱️ Czas oczekiwania:", value=gwiazdki(czas), inline=True)
    embed.add_field(name="📦 Przebieg zamówienia:", value=gwiazdki(przebieg), inline=True)
    embed.add_field(name="💬 Obsługa klienta:", value=gwiazdki(obsluga), inline=True)

    await interaction.response.send_message(embed=embed)

# =====================
# PANEL – VIEW
# =====================
class RBPanel(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.select(
        placeholder="Wybierz kategorię...",
        options=[
            discord.SelectOption(label="Budowle", emoji="🏗️"),
            discord.SelectOption(label="Skrypty", emoji="💻"),
            discord.SelectOption(label="Ubrania", emoji="👕"),
        ]
    )
    async def select_callback(self, interaction: discord.Interaction, select: discord.ui.Select):
        wybor = select.values[0]

        if wybor == "Budowle":
            embed = discord.Embed(title="🏗️ BUDOWLE", color=discord.Color.orange())
            embed.add_field(
                name="Cennik",
                value=(
                    "**Proste** → 10–40 Robux\n"
                    "**Średnie** → 40–75 Robux\n"
                    "**Trudne** → 75+ Robux"
                ),
                inline=False
            )

        elif wybor == "Skrypty":
            embed = discord.Embed(title="💻 SKRYPTY", color=discord.Color.blue())
            embed.add_field(
                name="Cennik",
                value=(
                    "**Nie zaawansowane** → 5–50 Robux\n"
                    "**Zaawansowane** → 50+ Robux"
                ),
                inline=False
            )

        elif wybor == "Ubrania":
            embed = discord.Embed(title="👕 UBRANIA", color=discord.Color.green())
            embed.add_field(
                name="Koszulki i spodnie",
                value=(
                    "**Prosta** → 6 Robux\n"
                    "**Trudna** → 8 Robux"
                ),
                inline=False
            )

        await interaction.response.send_message(embed=embed, ephemeral=True)

# =====================
# /PANEL
# =====================
@bot.tree.command(name="panel", description="Wyświetla panel zakupów")
async def panel(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🛒 RB × Cennik",
        description="Wybierz kategorię z listy poniżej",
        color=discord.Color.dark_purple()
    )

    await interaction.response.send_message(embed=embed, view=RBPanel())

# =====================
# START
# =====================
bot.run("MTQ1OTk1MDAzMTA2MTkxMzcyNw.G2ZczB.FwfskwBlzNKykIjSF_0rjCl446-jV7OEZYs9GE")