fn approved_count(batch: &[bool]) -> usize {
    batch.iter().filter(|&&entry| entry).count()
}

fn main() {
    let mut checked = 0;
    for n in 0..=12 {
        for mask in 0u32..(1 << n) {
            let batch: Vec<_> = (0..n).map(|i| mask & (1 << i) != 0).collect();
            let direct = mask.count_ones() as usize;
            assert_eq!(approved_count(&batch), direct);
            for split in 0..=n {
                let (left, right) = batch.split_at(split);
                assert_eq!(approved_count(left) + approved_count(right), direct);
                checked += 1;
            }
        }
    }
    assert_eq!(approved_count(&[true, false, false, false, true]), 2);
    println!("approval count example=2; split fixtures={checked}");
}
