import discord
from discord.ext import commands, tasks
from keep_alive import keep_alive
from itertools import cycle
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv('API_KEY')
intents = discord.Intents.default()
intents.message_content = True
client = commands.Bot(command_prefix=commands.when_mentioned_or(','), intents = intents)
status = cycle(['yes','no'])

@client.event
async def on_ready():
  change_status.start()
  print(f'We have logged in as {client.user}')
@tasks.loop(seconds=10)
async def change_status():
  await client.change_presence(activity=discord.Game(next(status)))
people = []
@client.command()
@commands.has_permissions(administrator=True)
async def start(ctx):
	button1 = discord.ui.Button(label="leave", style=discord.ButtonStyle.danger)
	button2 = discord.ui.Button(label="join", style=discord.ButtonStyle.success)
	embed = discord.Embed(color = discord.Color.teal(), title = "guild booster", description = "interest in guild boosters")
	async def button_callback1(interaction):
		if not interaction.user.name in people:
			people.append(interaction.user.name)
		await interaction.response.defer()
		await allcallback()
	async def button_callback2(interaction):
		if interaction.user.name in people:
			people.pop(people.index(interaction.user.name))
		await interaction.response.defer()
		await allcallback()
	button1.callback = button_callback2
	button2.callback = button_callback1
	async def allcallback():
		embed.clear_fields()
		for i in people:
			embed.add_field(name=i, value = "​", inline=True)
		await msg.edit(embed=embed, view=view)
		if len(people) >=2:
			user = await client.fetch_user(714565458132467812)
			await user.send('Use Guild Booster')
	view = discord.ui.View(timeout=None)
	view.add_item(button2)
	view.add_item(button1)
	msg = await ctx.send(embed=embed, view=view)
	await msg.edit(embed=embed, view=view)
keep_alive()

client.run(api_key)