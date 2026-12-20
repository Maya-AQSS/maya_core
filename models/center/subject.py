from odoo import api, models, fields
from odoo.exceptions import ValidationError

class Subject(models.Model):
  """
  Define una asignatura (módulo en ciclos formativos)
  """
    
  _name = 'maya_core.subject'
  _description = 'Asignatura'

  abbr = fields.Char(size = 8, required = True, translate = True, string = "Abreviatura")
  code = fields.Char(size = 11, required = True, string = "Código")
  name = fields.Char(required = True, translate = True, string = "Nombre")
  year = fields.Selection([('1', '1º'), ('2', '2º')], required = True, default = '1', string = "Curso")

  optional = fields.Boolean(default = False, string = "Optativa")
  
  # tutorias
  group_tutoring_hours = fields.Integer(default = 2, string = "Horas de tutorías colectivas", help="Número de horas de tutoría colectiva semanal para esta asignatura.")
  individual_tutoring_hours = fields.Integer(default = 2, string = "Horas de tutorías individuales", help="Número de horas de tutoría individual semanal para esta asignatura.")

  total_hours = fields.Integer(default = 100, string="Horas totales", help="Número total de horas para esta asignatura.")
  week_hours = fields.Integer(default = 2, string="Horas semanales", help="Número de horas semanales para esta asignatura (según currículo).")
  week_hours_teacher = fields.Integer(default = 2, string="Horas semanales profesor", help="Número de horas semanales para el profesor.")

  studies_ids = fields.Many2many('maya_core.study', string='Estudios', help='Estudios en los que se imparte')

  employees_ids = fields.One2many('maya_core.subject_employee_rel', 'subject_id', string = 'Profesorado')

  # dependencias entre asignaturas (p.ej. Matemáticas II depende de Matemáticas I)
  prerequisite_ids = fields.Many2many(
    'maya_core.subject',
    relation = 'maya_core_subject_dependency_rel',
    column1 = 'subject_id',
    column2 = 'prerequisite_id',
    string = 'Depende de',
    help = 'Asignaturas de las que depende esta asignatura (p.ej. Matemáticas II depende de Matemáticas I).')

  dependent_ids = fields.Many2many(
    'maya_core.subject',
    relation = 'maya_core_subject_dependency_rel',
    column1 = 'prerequisite_id',
    column2 = 'subject_id',
    string = 'Asignaturas dependientes',
    help = 'Asignaturas que dependen de esta asignatura.')

  @api.constrains('prerequisite_ids')
  def _check_prerequisite_ids(self):
    for record in self:
      if record in record.prerequisite_ids:
        raise ValidationError(f'La asignatura {record.name} no puede depender de sí misma.')
    if self._has_cycle('prerequisite_ids'):
      raise ValidationError('Las dependencias entre asignaturas no pueden ser circulares.')
