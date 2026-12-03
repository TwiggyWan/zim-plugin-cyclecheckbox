# Cycle checkbox states plugin for Zim
#
# Exposes two actions that rotate the checkbox on the cursor line (or all
# lines in the selection) through all states:
#   forward  :  [ ] -> [V] -> [X] -> [>] -> [<] -> [ ]
#   backward :  [ ] -> [<] -> [>] -> [X] -> [V] -> [ ]
#
# Installation
# ------------
# 1. Copy this file to the Zim plugins folder:
#        ~/.local/share/zim/plugins/cyclecheckbox.py
# 2. Restart Zim.
# 3. Enable the plugin: Edit -> Preferences -> Plugins -> check "Cycle Checkbox".
# 4. Set the Key Bindings to your liking (see below)

# Key bindings
# ------------
# Set them either:
# - through Preferences > Key Bindings > CycleCheckBoxPageViewExtension
# - or in this file
#
# defaults:
# F12       CycleCheckBoxPageViewExtension/cycle_checkbox
# Shift+F12 CycleCheckBoxPageViewExtension/cycle_checkbox_backwards

# Some Zim default bindings may need to be unset before using this plugin's default ones.

# Tested with Zim 0.76.3.

from zim.plugins import PluginClass
from zim.gui.pageview import PageViewExtension
from zim.gui.pageview.constants import CHECKBOXES
from zim.gui.pageview.lists import TextBufferList
from zim.actions import action


class CycleCheckboxPlugin(PluginClass):

	plugin_info = {
		'name': _('Cycle Checkbox'), # T: plugin name
		'description': _('Adds "Cycle Checkbox" actions that rotate a checkbox through all states (V, X, >, <), forward or backward. Bind them to F12 / Shift+F12 in Preferences -> Key bindings.'), # T: plugin description
                'author': '',
	}


class CycleCheckboxPageViewExtension(PageViewExtension):

	@action(_('Cycle Checkbox'), 'F12', menuhints='edit') # T: menu item
	def cycle_checkbox(self):
		self._cycle(1)

	@action(_('Cycle Checkbox Backwards'), '<shift>F12', menuhints='edit') # T: menu item
	def cycle_checkbox_backwards(self):
		self._cycle(-1)

	def _cycle(self, step):
		buffer = self.pageview.textview.get_buffer()
		recursive = self.pageview.preferences['recursive_checklist']
		if buffer.get_has_selection():
			buffer.foreach_line_in_selection(self._cycle_line, buffer, step, recursive)
		else:
			line = buffer.get_insert_iter().get_line()
			self._cycle_line(line, buffer, step, recursive)

	@staticmethod
	def _cycle_line(line, buffer, step, recursive):
		bullet = buffer.get_bullet(line)
		if bullet not in CHECKBOXES:
			return False

		i = CHECKBOXES.index(bullet)
		newbullet = CHECKBOXES[(i + step) % len(CHECKBOXES)]
		if recursive:
			row, clist = TextBufferList.new_from_line(buffer, line)
			clist.set_bullet(row, newbullet)
		else:
			buffer.set_bullet(line, newbullet)
		return True
