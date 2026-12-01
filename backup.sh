#!/bin/bash
# Backup script - runs daily to save your work
BACKUP_DIR="/home/aiku_zan/drms_backup"
SOURCE_DIR="/mnt/f/drms_backend"

mkdir -p $BACKUP_DIR
rsync -av --exclude 'venv' --exclude '__pycache__' --exclude '*.pyc' $SOURCE_DIR/ $BACKUP_DIR/
echo "✅ Backup completed at $(date)"
