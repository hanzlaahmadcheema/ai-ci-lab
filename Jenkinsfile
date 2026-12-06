pipeline {
  agent any
  stages {
    stage('Install') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install --timeout 60 --retries 5 -r requirements.txt
        '''
      }
    }
    stage('Risk Score') {
      steps {
        sh '''
          git fetch origin main:refs/remotes/origin/main || git fetch origin || true
          . .venv/bin/activate
          python ml/generate_history.py
          python ml/train.py
          BASE_REF="origin/${CHANGE_TARGET:-main}"
          python ml/predict_risk.py "$BASE_REF"
          python ml/flaky.py
        '''
        script {
          env.RISK = readFile('risk_level.txt').trim()
        }
      }
    }
    stage('Checks') {
      parallel {
        stage('Lint') {
          steps {
            sh '. .venv/bin/activate && flake8 app tests --max-line-length 100'
          }
        }
        stage('Tests') {
          steps {
            sh '''
              . .venv/bin/activate
              if [ "$RISK" = "LOW" ]; then
                python -m pytest tests -m core -v
              else
                python -m pytest tests -v
              fi
            '''
          }
        }
      }
    }
    stage('Performance Gate') {
      when {
        expression { return env.CHANGE_ID != null }
      }
      steps {
        sh '''
          git fetch origin main:refs/remotes/origin/main || git fetch origin || true
          . .venv/bin/activate
          BASE_REF="origin/${CHANGE_TARGET:-main}"
          git checkout "$BASE_REF" -- app
          python -m perf.measure perf/baseline.json
          git checkout HEAD -- app
          python -m perf.measure perf/current.json
          python perf/perf_gate.py
        '''
      }
    }
  }
  post {
    failure {
      sh '''
        echo "=== Risk Report ==="
        cat risk_comment.md || true
        echo "=== Quarantine List ==="
        cat quarantine.txt || true
      '''
    }
    always {
      archiveArtifacts artifacts: 'risk_comment.md, quarantine.txt', allowEmptyArchive: true
    }
  }
}
