from odoo import models, fields, api, _
from odoo.exceptions import UserError

class Equipment(models.Model):
    _name = 'equipment.management.equipment'
    _description = 'Equipment Details'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Equipment Name', required=True, tracking=True)
    serial_number = fields.Char(string='Serial Number', required=True, copy=False, index=True, tracking=True)
    category = fields.Selection([
        ('computer', 'Computer'),
        ('phone', 'Phone'),
        ('tool', 'Tool'),
        ('accessory', 'Accessory'),
    ], string='Category', default='computer', tracking=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    
    status = fields.Selection([
        ('available', 'Available'),
        ('assigned', 'Assigned'),
        ('maintenance', 'Under Maintenance'),
        ('lost', 'Lost'),
    ], string='Status', default='available', tracking=True, index=True)
    
    current_employee_id = fields.Many2one('hr.employee', string='Current Employee', compute='_compute_current_employee', store=True, index=True, tracking=True)
    
    assignment_ids = fields.One2many('equipment.management.assignment', 'equipment_id', string='Assignment History')
    
    notes = fields.Text(string='Notes')

    _sql_constraints = [
        ('serial_number_uniq', 'unique (serial_number)', 'The serial number must be unique!')
    ]

    @api.depends('assignment_ids.state', 'assignment_ids.employee_id')
    def _compute_current_employee(self):
        for record in self:
            active_assignment = record.assignment_ids.filtered(lambda a: a.state == 'active')
            if active_assignment:
                record.current_employee_id = active_assignment[0].employee_id.id
            else:
                record.current_employee_id = False

    def action_mark_available(self):
        for record in self:
            if record.status not in ['assigned', 'maintenance']:
                raise UserError(_('Only assigned or maintenance equipment can be made available.'))
            active_assignment = record.assignment_ids.filtered(lambda a: a.state == 'active')
            if active_assignment:
                active_assignment.write({
                    'return_date': fields.Date.today(),
                })
            record.status = 'available'

    def action_mark_maintenance(self):
        for record in self:
            if record.status not in ['available', 'assigned']:
                raise UserError(_('Equipment must be available or assigned to be sent to maintenance.'))
            active_assignment = record.assignment_ids.filtered(lambda a: a.state == 'active')
            if active_assignment:
                active_assignment.write({
                    'return_date': fields.Date.today(),
                })
            record.status = 'maintenance'

    def action_mark_lost(self):
        for record in self:
            if record.status != 'maintenance':
                raise UserError(_('Only equipment under maintenance can be marked as lost.'))
            active_assignment = record.assignment_ids.filtered(lambda a: a.state == 'active')
            if active_assignment:
                active_assignment.write({
                    'return_date': fields.Date.today(),
                })
            record.status = 'lost'
            
    def action_assign(self):
        action = self.env["ir.actions.actions"]._for_xml_id("equipment_management.action_equipment_assignment")
        action['context'] = {
            'default_equipment_id': self.id,
            'default_assignment_date': fields.Date.today()
        }
        action['views'] = [(False, 'form')]
        action['target'] = 'new'
        return action
