import discord
from discord.ext import commands
from discord.ui import View, Button

TOKEN = "MTUwMTg5OTU3MTIzNDczNDI3Mg.GuOxqx.Z3KJDn7XeWUfZn4Lq0dR1Ocqgm-TKeOLiB-Tb4"
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

VERIFY_ROLE_NAME = "﹒Verified ﹒‹𝟹"

class VerifyView(View):

    @discord.ui.button(label="Verify", style=discord.ButtonStyle.green)
    async def verify(self, interaction: discord.Interaction, button: Button):

        role = discord.utils.get(
            interaction.guild.roles,
            name=VERIFY_ROLE_NAME
        )

        if role:
            await interaction.user.add_roles(role)

            await interaction.response.send_message(
                "You are now verified!",
                ephemeral=True
            )
        else:
            await interaction.response.send_message(
                "Verified role not found.",
                ephemeral=True
            )

@bot.command()
async def setup(ctx):

    await ctx.send(
        "Click the button below to verify:",
        view=VerifyView()
    ) 
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

bot.run(TOKEN)