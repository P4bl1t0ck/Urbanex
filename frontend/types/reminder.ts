// Lote 10 (DS-58): recordatorios de seguimiento (HU-32). Respuestas de
// GET /api/opportunities/reminders/ y POST /api/opportunities/reminders/<id>/attend/
// (apps.opportunities.serializers.ReminderSerializer).

export type ReminderType = "INACTIVIDAD" | "VISITA_MANANA" | "DOC_POR_VENCER" | "NUEVA_ASIGNACION";

export type Reminder = {
  id: number;
  reminder_type: ReminderType;
  reminder_type_display: string;
  message: string;
  agent: string;
  is_attended: boolean;
  attended_at: string | null;
  attended_by: string | null;
  created_at: string;
  opportunity: {
    id: number;
    contact_name: string;
    property_title: string;
    status: string;
    status_display: string;
  };
};

export type ReminderListResponse = {
  count: number;
  results: Reminder[];
};
