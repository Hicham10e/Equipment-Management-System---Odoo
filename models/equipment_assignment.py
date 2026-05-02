from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class EquipmentAssignment(models.Model):
    _name = 'equipment.management.assignment'
    _description = 'Equipment Assignment'
    _order = 'assignment_date desc, id desc'

    equipment_id = fields.Many2one('equipment.management.equipment', string='Equipment', required=True, ondelete='cascade', index=True)
    employee_id = fields.Many2one('hr.employee', string='Employee', required=True, index=True)
    
    assignment_date = fields.Date(string='Assignment Date', default=fields.Date.context_today, required=True, index=True)
    return_date = fields.Date(string='Return Date')
    notes = fields.Text(string='Notes')
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    
    state = fields.Selection([
        ('active', 'Active'),
        ('returned', 'Returned'),
    ], string='Status', compute='_compute_state', store=True, index=True)
    
    @api.depends('return_date')
    def _compute_state(self):
        for record in self:
            if record.return_date:
                record.state = 'returned'
            else:
                record.state = 'active'

    @api.constrains('assignment_date', 'return_date')
    def _check_dates(self):
        for record in self:
            if record.return_date and record.return_date < record.assignment_date:
                raise ValidationError(_("Return Date cannot be before Assignment Date."))

    @api.constrains('equipment_id', 'state')
    def _check_single_active_assignment(self):
        for record in self:
            if record.state == 'active':
                domain = [
                    ('equipment_id', '=', record.equipment_id.id),
                    ('state', '=', 'active'),
                    ('id', '!=', record.id)
                ]
                if self.search_count(domain) > 0:
                    raise ValidationError(_("The equipment is already assigned. Please return it first."))

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for record in records:
            if record.state == 'active':
                record.equipment_id.sudo().status = 'assigned'
        return records

    def write(self, vals):
        res = super(EquipmentAssignment, self).write(vals)
        if 'return_date' in vals:
            for record in self:
                if record.state == 'returned':
                    record.equipment_id.sudo().status = 'available'
        return res
