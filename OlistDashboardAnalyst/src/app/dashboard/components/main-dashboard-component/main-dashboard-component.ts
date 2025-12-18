import { Component, OnInit } from '@angular/core';
import {  ChartConfiguration, ChartOptions, ChartType ,BarController} from 'chart.js';
import { Chart } from 'chart.js/auto'
import { DashboardService } from '../../../services/dashboard-service';
import { Observable } from 'rxjs';
import { Client, DashboardStats } from '../../../models/dashboard.model';
import { limit } from '../../../models/search-element.model';

@Component({
  selector: 'app-main-dashboard-component',
  standalone: false,
  templateUrl: './main-dashboard-component.html',
  styleUrl: './main-dashboard-component.css',
})
export class MainDashboardComponent implements OnInit {
     statData$!:Observable<DashboardStats> ;
     dashBoardData!: DashboardStats;
     clients$!:Observable<Client[]>
     clusterSignifications: string[] = [
  "VIP et Fidèle",
  "Potentiel",
  "À risque",
  "Perdu et Standard"
]

         barChartOptions: ChartOptions = {
        responsive: true,
        // More Chart.js options can be added here
      };

       barChartLabels: string[] = ['2006', '2007', '2008', '2009', '2010', '2011', '2012'];
       barChartType: ChartType = 'bar';
       barChartLegend = true;

       barChartData: ChartConfiguration['data']['datasets'] = [
        { data: [65, 59, 80, 81, 56, 55, 40], label: 'Series A' },
        { data: [28, 48, 40, 19, 86, 27, 90], label: 'Series B' }
      ];
      cart: any;
      SalesChart: any;
      categoryChart: any;
      segmentChart: any;
      geoChart: any;
      RfmClustersChart: any;

  constructor(private dashboardService: DashboardService) { }

  ngOnInit(): void {
      this.statData$ =this.dashboardService.getDashboardStats();
      this.statData$.subscribe((stats) => {
        this.dashBoardData = stats;
        console.log(stats);
        /*this.buildSalesEvolutionChart();
    this.buildProductCategoriesChart();
    this.buildRfmClustersChart();
    this.buildRfmSegmentsChart();*/
         this.SalesChart=new Chart('salesChart', {
            type: 'line',
            data: {
                labels: stats.sales_evolution.map(se => se.month),
                datasets: [{
                    label: 'Ventes '+stats.sales_evolution[0].month.slice(0,4)+'-'+stats.sales_evolution[stats.sales_evolution.length-1].month.slice(0,4),
                    data: stats.sales_evolution.map(se => se.total),
                    borderColor: '#6366f1',
                    backgroundColor: 'rgba(99, 102, 241, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: true,
                        position: 'top'
                    }
                }
            }
        });
        this.categoryChart=new Chart('categoryChart', {
            type: 'doughnut',
            data: {
                labels: stats.product_categories.map(pc => pc.category),
                datasets: [{
                    data: stats.product_categories.map(pc => pc.total),
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'right'
                    }
                }
            }
        });
        this.segmentChart=new Chart('segmentChart', {
            type: 'bar',
            data: {
                labels: stats.rfm_summary.segments_summary.map(ss => ss.Segment),
                datasets: [{
                    label: 'Nombre de Clients',
                    data: stats.rfm_summary.segments_summary.map(ss => ss.num_clients),
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
        this.RfmClustersChart=new Chart('rfmClustersChart', {
            type: 'bar',
            data: {
                labels: stats.rfm_summary.clusters_summary.map(cs => this.clusterSignifications[3-cs.Cluster]),
                datasets: [{
                    label: 'Clients par État',
                    data: stats.rfm_summary.clusters_summary.map(cs => cs.monetary_mean),
                    backgroundColor: '#8b5cf6'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
      });
      this.clients$=this.dashboardService.clients$;
      this.clients$.subscribe(data=>{
        console.log(data);
      });
      this.dashboardService.getClientFromServer({page:1,per_page:5});

       

  }
   // ---------------------------
  // 1. SALES EVOLUTION (LINE)
  // ---------------------------
  buildSalesEvolutionChart() {
    const months = this.dashBoardData.sales_evolution.map((m: any) => m.month);
    const totals = this.dashBoardData.sales_evolution.map((m: any) => m.total);

    this.SalesChart=new Chart("salesChart", {
      type: "line",
      data: {
        labels: months,
        datasets: [{
          label: "Évolution des ventes mensuelles",
          data: totals,
          borderWidth: 2,
          tension: 0.3,
        }]
      }
    });
  }

  // ---------------------------
  // 2. PRODUCT CATEGORIES (BAR)
  // ---------------------------
  buildProductCategoriesChart() {
    const categories = this.dashBoardData.product_categories.map((c: any) => c.category);
    const totals = this.dashBoardData.product_categories.map((c: any) => c.total);

   this.categoryChart = new Chart("categoryChart", {
      type: "bar",
      data: {
        labels: categories,
        datasets: [{
          label: "Ventes par catégorie",
          data: totals,
          borderWidth: 1,
        }]
      },
      options: {
        indexAxis: "y",
        responsive: true,
        maintainAspectRatio: false,
      }
    });
  }

  // ----------------------------------------
  // 3. RFM CLUSTERS (BAR CHART)
  // ----------------------------------------
  buildRfmClustersChart() {
    const clusters = this.dashBoardData.rfm_summary.clusters_summary.map((c: any) => "Cluster " + c.Cluster);
    const monetary = this.dashBoardData.rfm_summary.clusters_summary.map((c: any) => c.monetary_mean);

  this.RfmClustersChart = new Chart("rfmClustersChart", {
      type: "bar",
      data: {
        labels: clusters,
        datasets: [{
          label: "Dépense moyenne par Cluster",
          data: monetary,
          borderWidth: 1,
        }]
      }
    });
  }

  // ----------------------------------------
  // 4. RFM SEGMENTS (DOUGHNUT)
  // ----------------------------------------
  buildRfmSegmentsChart() {
    const segments = this.dashBoardData.rfm_summary.segments_summary.map((s: any) => s.Segment);
    const counts = this.dashBoardData.rfm_summary.segments_summary.map((s: any) => s.num_clients);

  this.segmentChart = new Chart("segmentChart", {
      type: "doughnut",
      data: {
        labels: segments,
        datasets: [{
          label: "Segments Clients",
          data: counts,
        }]
      }
    });
  }

}
