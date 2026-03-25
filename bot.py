import discord
from discord.ext import commands
from discord.ui import Button, View

TOKEN = MTQzMzEyMDgyMzkyOTA3Nzc5MA.GKWcjD.mJookF6vC9rjR25CAv038P3tyV7Vb__GcBP7IQ  # 
GUILD_ID = 1304564477152202862  # 
TICKET_CATEGORY_ID = 1366447608721178735  # 
ADMIN_ROLE_ID = 1304567009656307735  # 

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

APPLICATION_TEMPLATE = """
**📝 Шаблон заявки:**

1. Ім'я:
2. Звідки ви:
3. Вік (від 16 років):
4. Середній онлайн на день:
5. Кількість годин у Rust:
6. Досвід гри в кланах:
7. Скільки стабільно кіллів на сервері R2 (мін. 35):
8. Посилання на Steam профіль:
9. Звідки дізнались про клан:
10. Напрямок у Rust (білд / PvP / фарм тощо):

**⚙️ Вимоги до кандидатів:**
- Від 3 000 годин у Rust
- Вік 16+
- Від 35 FC (R2)
- Серйозне ставлення і повна віддача
- Активність, командна гра, адекватність
"""

@bot.event
async def on_ready():
    print(f"✅ Бот запущен як {bot.user}")

@bot.command()
async def заявка(ctx):
    """Создает тикет-заявку"""
    guild = ctx.guild
    category = guild.get_channel(TICKET_CATEGORY_ID)
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        ctx.author: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        guild.get_role(ADMIN_ROLE_ID): discord.PermissionOverwrite(read_messages=True, send_messages=True)
    }
    ticket_channel = await guild.create_text_channel(f"заявка-{ctx.author.name}", category=category, overwrites=overwrites)

    embed = discord.Embed(
        title="📩 Подати заявку в клан",
        description=APPLICATION_TEMPLATE,
        color=0x2ecc71
    )
    embed.set_footer(text="Заповніть форму нижче і чекайте відповіді від адміністрації.")

    # Кнопки управления заявкой
    accept_btn = Button(label="✅ Прийняти", style=discord.ButtonStyle.success)
    deny_btn = Button(label="❌ Відхилити", style=discord.ButtonStyle.danger)
    close_btn = Button(label="🔒 Закрити тикет", style=discord.ButtonStyle.secondary)

    async def accept_callback(interaction):
        if ADMIN_ROLE_ID in [role.id for role in interaction.user.roles]:
            await ticket_channel.send(f"✅ {ctx.author.mention}, вашу заявку прийнято!")
        else:
            await interaction.response.send_message("У вас немає прав для цього.", ephemeral=True)

    async def deny_callback(interaction):
        if ADMIN_ROLE_ID in [role.id for role in interaction.user.roles]:
            await ticket_channel.send(f"❌ {ctx.author.mention}, вашу заявку відхилено.")
        else:
            await interaction.response.send_message("У вас немає прав для цього.", ephemeral=True)

    async def close_callback(interaction):
        await ticket_channel.delete(reason="Тикет закрито")

    accept_btn.callback = accept_callback
    deny_btn.callback = deny_callback
    close_btn.callback = close_callback

    view = View()
    view.add_item(accept_btn)
    view.add_item(deny_btn)
    view.add_item(close_btn)

    await ticket_channel.send(embed=embed, view=view)
    await ctx.send(f"🆕 Тикет створено: {ticket_channel.mention}")

bot.run(TOKEN)
