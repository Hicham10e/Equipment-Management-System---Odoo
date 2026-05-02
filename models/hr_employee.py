from odoo import models, fields

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    assignment_history_ids = fields.One2many('equipment.management.assignment', 'employee_id', string='Assignment History')
    
    current_equipment_ids = fields.Many2many(
        'equipment.management.equipment',
        compute='_compute_current_equipments',
        string='Current Equipment'
    )
    
    def _compute_current_equipments(self):
        for employee in self:
            active_assignments = employee.assignment_history_ids.filtered(lambda a: a.state == 'active')
            employee.current_equipment_ids = active_assignments.mapped('equipment_id')
