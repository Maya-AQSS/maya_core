{
    'name': "Maya | Core",
    'version': '19.0.1.1',

    'summary': "Módulo (Core) para la gestión interna del CEED",

    'description': """
        Módulo central de Odoo del sistema Maya AQSS. Se encarga de simplificar y automatizar el trabajo de un centron de educación a distancia.

        Implementa la funcionalidad básica que será utilizada por otras extensiones como:
         - Maya | Valid: gestión de las convalidaciones,
         - Maya | Report: generación de informes
         - Maya | Students: gestión de tareas relativas a estudiantes: anulaciones...
         - Maya | Bookings: gestión de reservas: espacios, material personal de apoyo...

        Este módulo permite entre otras cosas
         - Control de profesores y sus roles
         - Control de enseñanzas: módulos y asignaturas
         - Generación automática de calendiario escolar y horario
         - Gestión de las aulas virtuales
         - Gestión de las tareas automatizadas (CronJobs)
         - Gestión de las notificaciones (envío  de mails) al profesorado
         - Publicación en RabbitMQ (estándar de mensajería Maya) de errores de negocio, auditoría y
           notificaciones, después del commit (models/messaging, support/amqp.py)
    """,

    'website': "https://portal.edu.gva.es/ceedcv/",
    'author': 'Alfredo Oltra',
    'maintainer': 'Alfredo Oltra <alfredo.ptcf@gmail.com>',

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Productivity',

    'license': 'AGPL-3',
    'price': 0,

    # any module necessary for this one to work correctly
    'depends': ['base', 'web', 'auth_oidc'],

    # external dependencies that have to be installed. Can be python or bin dependencies
    # Only checks whether the dependency is installed. Not install the dependency!!
    'external_dependencies': {
       # 'python': ['pika'],
    },

    # always loaded
    'data': [
        # seguridad
        'security/security_groups.xml',
        'security/core_access.xml',
        # configuraciones
        'data/config/auth_providers.xml',
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/config_settings_view.xml',
        'views/templates.xml',
        # datos de modelos
        'data/companies.xml', # Los tipos de estudios impartidos en el centro
        'data/center/maya_core.location.csv',
        'data/center/maya_core.session_schedule.csv',
        'data/center/maya_core.place.csv',
        'data/center/maya_core.team.csv',
        'data/center/maya_core.study.csv',
        'data/center/maya_core.school_group.csv',
        'data/center/subjects/cf/tic.xml',
        'data/center/subjects/cf/aif.xml',
        'data/center/subjects/cf/cim.xml',
        'data/center/subjects/cf/optional.xml',
        'data/center/subjects/cf/common.xml',
        'data/center/subjects/bch/comunes.xml',
        
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],

    'installable': True,
    'application': True,
}

