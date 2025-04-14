{
  'eventId': '...',  # Unique ID for the event
  'eventType': 'providers/cloud.firestore/eventTypes/document.update',
  'resource': 'projects/your-project-id/databases/(default)/documents/alerts/your-alert-name',
  'service': 'firestore.googleapis.com',
  'data': {
    'value': {
      'createTime': '2024-01-01T00:00:00.000000Z',
      'fields': {
        'data': {
          'arrayValue': {
            'values': [
              {
                'mapValue': {
                  'fields': {
                    'coin': {
                      'stringValue': 'RSRUSDT'
                    },
                    'side': {
                      'stringValue': 'long'
                    }
                  }
                }
              },
              {
                'mapValue': {
                  'fields': {
                    'coin': {
                      'stringValue': 'RONUSDT'
                    },
                    'side': {
                      'stringValue': 'long'
                    }
                  }
                }
              },
              {
                'mapValue': {
                  'fields': {
                    'coin': {
                      'stringValue': 'SOLUSDT'
                    },
                    'side': {
                      'stringValue': 'long'
                    }
                  }
                }
              },
              {
                'mapValue': {
                  'fields': {
                    'coin': {
                      'stringValue': 'SLERFUSDT'
                    },
                    'side': {
                      'stringValue': 'long'
                    }
                  }
                }
              }
            ]
          }
        }
      },
      'name': 'projects/your-project-id/databases/(default)/documents/alerts/your-alert-name',
      'updateTime': '2024-01-01T00:00:00.000000Z'
    },
    'oldValue': { # Only present on update/delete
      'createTime': '2023-12-31T23:59:59.999999Z',
      'fields': {
        'data': {
          'arrayValue': {
            'values': [ # Previous data here ]
          }
        }
      },
      'name': 'projects/your-project-id/databases/(default)/documents/alerts/your-alert-name',
      'updateTime': '2023-12-31T23:59:59.999999Z'
    },
    'updateMask': { # Only present on update
      'fieldPaths': [
        'data'
      ]
    }
  }
}
